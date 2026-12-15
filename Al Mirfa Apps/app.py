import os,json,secrets,hmac,time
from datetime import timedelta, datetime, timezone, date
from pathlib import Path
from contextlib import contextmanager
from flask import Flask,request,session,jsonify,render_template_string,Response
from itsdangerous import URLSafeTimedSerializer, BadSignature
from werkzeug.security import generate_password_hash,check_password_hash
import mysql.connector
from dotenv import load_dotenv
BASE=Path(__file__).parent
load_dotenv(BASE/'.env')
CAT=json.loads((BASE/'catalog.json').read_text(encoding='utf-8'))
app=Flask(__name__)
app.secret_key=os.environ['APP_SECRET']
app.config.update(PERMANENT_SESSION_LIFETIME=timedelta(days=7),SESSION_REFRESH_EACH_REQUEST=False,SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',SESSION_COOKIE_SECURE=os.getenv('COOKIE_SECURE','0')=='1')
@contextmanager
def db():
    c=mysql.connector.connect(host=os.getenv('DB_HOST','localhost'),user=os.environ['DB_USER'],password=os.environ['DB_PASSWORD'],database='al_mirfa',time_zone='+00:00')
    cur=c.cursor(dictionary=True)
    try:
        yield cur
        c.commit()
    except Exception:
        c.rollback();raise
    finally:
        cur.close();c.close()
def err(msg,status=400):return jsonify(error=msg),status
def payload():return request.get_json(silent=True) or {}
def keys(ids):
    return ['place-'+i for i in ids]+['level-'+str(m[0]) for m in CAT['milestones'] if m[0]>1 and len(ids)>=m[0]]+[str(i) for i,t in enumerate(CAT['trails']) if set(t['ids'])<=set(ids)]
def today():return datetime.now(timezone(timedelta(hours=4))).date()
def state(c,u,day=None):
    day=day or today()
    c.execute('SELECT checkpoint_id,visited_at FROM visits WHERE user_id=%s AND visit_day=%s',(u,day));v={r['checkpoint_id']:r['visited_at'].isoformat()+'Z' for r in c.fetchall()}
    c.execute('SELECT reward_key,reward_day,redeemed_at FROM rewards WHERE user_id=%s ORDER BY reward_day DESC',(u,))
    rows=[dict(key=r['reward_key'],day=r['reward_day'].isoformat(),redeemed_at=r['redeemed_at'].isoformat()+'Z' if r['redeemed_at'] else None) for r in c.fetchall()]
    c.execute('SELECT reward_key,reward_day,code FROM vouchers WHERE user_id=%s AND expires_at>UTC_TIMESTAMP()',(u,))
    pending={(r['reward_key'],r['reward_day'].isoformat()):r['code'] for r in c.fetchall()}
    for r in rows:r['pending_code']=pending.get((r['key'],r['day'])) if not r['redeemed_at'] else None
    return dict(visits=v,redeemed={r['key']:True for r in rows if r['day']==day.isoformat() and r['redeemed_at']},earned=rows,day=day.isoformat(),trail=0)
def reconcile_rewards(c,u,day):
    c.execute('SELECT checkpoint_id FROM visits WHERE user_id=%s AND visit_day=%s',(u,day))
    ids={r['checkpoint_id'] for r in c.fetchall()}
    c.execute('SELECT reward_key FROM rewards WHERE user_id=%s AND reward_day=%s',(u,day))
    existing={r['reward_key'] for r in c.fetchall()}
    fresh=[]
    for k in keys(ids):
        if k not in existing:
            c.execute('INSERT INTO rewards(user_id,reward_key,reward_day) VALUES(%s,%s,%s)',(u,k,day))
            fresh.append(k)
    return fresh

def profile(c,u):
    c.execute('SELECT id,name,email FROM users WHERE id=%s FOR UPDATE',(u,));user=c.fetchone()
    day=today()
    c.execute('SELECT DISTINCT visit_day FROM visits WHERE user_id=%s',(u,))
    days=[r['visit_day'] for r in c.fetchall()]
    for visit_day in days:reconcile_rewards(c,u,visit_day)
    return dict(user=user,state=state(c,u,day))
@app.errorhandler(mysql.connector.Error)
def database_error(e):
    app.logger.error('Database operation failed: %s',type(e).__name__);return err('Database unavailable or request could not be saved.',503)
@app.before_request
def guard():
    if request.method=='POST' and not request.is_json:return err('JSON required',415)
    if request.path.startswith('/api/') and request.path not in ['/api/register','/api/login'] and (not session.get('uid') or time.time() >= session.get('expires_at',0)):return err('Sign in first',401)
@app.after_request
def no_cache(response):
    if request.path.startswith('/api/') or request.path in ('/','/static/index.html','/vendor'):
        response.headers['Cache-Control']='no-store'
    return response
@app.get('/')
def index():return app.send_static_file('index.html')
@app.post('/api/register')
@app.post('/api/login')
def auth():
    d=payload();email=str(d.get('email','')).strip().lower();pw=str(d.get('password',''));name=str(d.get('name','')).strip()
    if len(email)>254 or '@' not in email or not 8<=len(pw)<=128:return err('Enter a valid email and password (8-128 characters).')
    with db() as c:
        c.execute('SELECT * FROM users WHERE email=%s',(email,));r=c.fetchone()
        if request.path.endswith('register'):
            if r:return err('Account already exists',409)
            if not 1<=len(name)<=60:return err('Enter your name')
            c.execute('INSERT INTO users(name,email,password_hash) VALUES(%s,%s,%s)',(name,email,generate_password_hash(pw)));u=c.lastrowid
        else:
            if not r or not check_password_hash(r['password_hash'],pw):return err('Incorrect email or password',401)
            u=r['id']
        c.execute('INSERT INTO login_history(user_id) VALUES(%s)',(u,));out=profile(c,u)
    session.clear();session.permanent=True;session['expires_at']=int(time.time())+7*86400;session['uid']=u;return jsonify(out)
@app.get('/api/me')
def me():
    with db() as c:return jsonify(profile(c,session['uid']))
@app.post('/api/logout')
def logout():session.clear();return jsonify(ok=True)
@app.post('/api/scan')
def scan():
    u=session['uid'];d=payload();token=d.get('token');expected=d.get('expected_checkpoint')
    if expected is not None and (not isinstance(expected,str) or expected not in CAT['places']):return err('Invalid selected checkpoint')
    if not isinstance(token,str) or len(token)>100:return err('Invalid QR code')
    with db() as c:
        c.execute('SELECT id FROM users WHERE id=%s FOR UPDATE',(u,));c.fetchone()
        c.execute('SELECT id,name FROM checkpoints WHERE qr_token=%s',(token,));r=c.fetchone()
        if not r:return err('Invalid checkpoint QR code')
        if expected is not None and r['id']!=expected:
            return jsonify(error='Wrong checkpoint',code='wrong_checkpoint',expected=CAT['places'][expected][0],scanned=r['name']),409
        day=today()
        c.execute('SELECT checkpoint_id FROM visits WHERE user_id=%s AND checkpoint_id=%s AND visit_day=%s',(u,r['id'],day))
        new=c.fetchone() is None
        if new:
            c.execute('INSERT INTO visits(user_id,checkpoint_id,visit_day) VALUES(%s,%s,%s)',(u,r['id'],day))
        fresh=reconcile_rewards(c,u,day)
        s=state(c,u,day)
        return jsonify(state=s,new_rewards=fresh,duplicate=not new,checkpoint=r['name'],message='Stamp collected: '+r['name'] if new else 'Stamp already collected')
def voucher_signer():
    return URLSafeTimedSerializer(app.secret_key,salt='mirfa-voucher-v2')
@app.post('/api/redeem')
def redeem():
    u=session['uid'];k=payload().get('key')
    try:day=date.fromisoformat(payload().get('day',''))
    except (ValueError,TypeError):return err('Invalid reward date')
    if not isinstance(k,str):return err('Invalid reward')
    with db() as c:
        c.execute('SELECT redeemed_at FROM rewards WHERE user_id=%s AND reward_key=%s AND reward_day=%s FOR UPDATE',(u,k,day));r=c.fetchone()
        if not r or r['redeemed_at'] is not None:return err('Reward unavailable or already redeemed',409)
        c.execute('SELECT code FROM vouchers WHERE user_id=%s AND reward_key=%s AND reward_day=%s AND expires_at>UTC_TIMESTAMP()',(u,k,day));old=c.fetchone()
        if old:return jsonify(code=old['code'])
        for attempt in range(12):
            code=str(secrets.randbelow(90000000)+10000000)
            try:
                c.execute('INSERT INTO vouchers(code,user_id,reward_key,reward_day,expires_at) VALUES(%s,%s,%s,%s,UTC_TIMESTAMP()+INTERVAL 10 MINUTE) ON DUPLICATE KEY UPDATE code=IF(user_id=VALUES(user_id) AND reward_key=VALUES(reward_key) AND reward_day=VALUES(reward_day),VALUES(code),code),expires_at=IF(user_id=VALUES(user_id) AND reward_key=VALUES(reward_key) AND reward_day=VALUES(reward_day),VALUES(expires_at),expires_at)',(code,u,k,day))
                c.execute('SELECT code FROM vouchers WHERE user_id=%s AND reward_key=%s AND reward_day=%s AND expires_at>UTC_TIMESTAMP()',(u,k,day));row=c.fetchone()
                if row:return jsonify(code=row['code'])
            except mysql.connector.IntegrityError:continue
        return err('Could not generate voucher. Try again.',503)
@app.route('/vendor',methods=['GET','POST'])
def vendor():
    pw=os.getenv('VENDOR_PASSWORD','');auth=request.authorization
    if not pw or len(pw)<12:return 'Configure VENDOR_PASSWORD (12+ characters) in .env',503
    if not auth or auth.username!='vendor' or not hmac.compare_digest(auth.password or '',pw):return Response('Vendor sign-in required',401,{'WWW-Authenticate':'Basic realm="Mirfa vendor"'})
    message='';code='';details=None
    if request.method=='POST':
        if not request.is_json:return err('JSON required',415)
        d=payload();code=str(d.get('code',''))
        if len(code)!=8 or not code.isascii() or not code.isdigit():return err('Enter the eight-digit voucher number.')
        with db() as c:
            c.execute('SELECT user_id,reward_key,reward_day FROM vouchers WHERE code=%s AND expires_at>UTC_TIMESTAMP()',(code,));v=c.fetchone()
            if not v:return err('Invalid or expired voucher. Ask visitor to generate a new one.')
            u,k,day=v['user_id'],v['reward_key'],v['reward_day']
            c.execute('SELECT r.redeemed_at,u.name FROM rewards r JOIN users u ON u.id=r.user_id WHERE r.user_id=%s AND r.reward_key=%s AND r.reward_day=%s',(u,k,day));r=c.fetchone()
            if not r or r['redeemed_at'] is not None:return err('Reward unavailable or already redeemed',409)
            if d.get('approve') is True:
                c.execute('UPDATE rewards SET redeemed_at=CURRENT_TIMESTAMP WHERE user_id=%s AND reward_key=%s AND reward_day=%s AND redeemed_at IS NULL AND EXISTS (SELECT 1 FROM vouchers WHERE code=%s AND user_id=%s AND reward_key=%s AND reward_day=%s AND expires_at>UTC_TIMESTAMP())',(u,k,day,code,u,k,day))
                if not c.rowcount:return err('Already redeemed',409)
                return jsonify(message='Successfully redeemed')
            return jsonify(message='Valid voucher',visitor=r['name'],reward=k)
    return render_template_string("""<!doctype html><meta name="viewport" content="width=device-width"><title>Al Mirfa Vendor</title><style>body{background:#123c32;color:#123c32;font:18px system-ui;padding:24px}main{background:#faf6ed;border-radius:18px;padding:24px;max-width:650px;margin:auto}textarea,button{box-sizing:border-box;width:100%;padding:12px;margin:8px 0;font:inherit}button{background:#123c32;color:white;border:0;border-radius:8px}</style><main><h1>Al Mirfa Vendor Portal</h1><p>Demo only. Paste the visitor voucher and verify the reward before approving.</p><textarea id="code" aria-label="Voucher code"></textarea><button onclick="check(false)">Verify voucher</button><p id="msg" role="status"></p><button id="approve" hidden onclick="check(true)">Approve redemption</button></main><script>let verified='';const code=document.getElementById('code'),msg=document.getElementById('msg'),approve=document.getElementById('approve');code.oninput=()=>{approve.hidden=true;verified=''};async function check(a){let token=code.value.trim();if(a&&token!==verified)return;approve.hidden=true;try{let r=await fetch('/vendor',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code:token,approve:a})}),d=await r.json();msg.textContent=r.ok?(a?d.message:d.message+' | '+d.visitor+' | '+d.reward):d.error;if(r.ok&&!a&&code.value.trim()===token){verified=token;approve.hidden=false}}catch(e){msg.textContent='Connection failed. Try again.'}}</script>""")
if __name__=='__main__':app.run(host='127.0.0.1',port=5000)
