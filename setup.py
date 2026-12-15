from app import db,CAT,BASE
import qrcode
(BASE/"qr_codes").mkdir(exist_ok=True)
with db() as c:
    for k,v in CAT['places'].items():
        c.execute('INSERT INTO checkpoints(id,name,qr_token) VALUES(%s,%s,%s) ON DUPLICATE KEY UPDATE name=VALUES(name),qr_token=VALUES(qr_token)',(k,v[0],CAT['tokens'][k]))
        qrcode.make(CAT['tokens'][k]).save(BASE/'qr_codes'/f'{k}.png')
print('16 checkpoints seeded and QR images generated.')
