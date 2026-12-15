# Al Mirfa 2.0
1. Install MySQL Server, Workbench and Python 3.10+.
2. Run schema.sql in Workbench as an administrator. Create a dedicated account using the SQL below (replace the password):
   CREATE USER 'mirfa_app'@'localhost' IDENTIFIED BY 'your_unique_password';
   GRANT SELECT, INSERT, UPDATE ON al_mirfa.* TO 'mirfa_app'@'localhost';
3. In a terminal in this folder run `python -m pip install -r requirements.txt`.
4. Copy .env.example to .env, fill in DB_PASSWORD, and set APP_SECRET to the output of `python -c "import secrets; print(secrets.token_hex(32))"`.
5. Run `python setup.py` to seed checkpoints and generate 16 QR PNG files in qr_codes. Keep catalog.json unchanged to preserve printed QR codes.
6. Run `python app.py`, open http://localhost:5000. Register a test account, then scan a QR image printed or displayed on another screen.
7. For phone testing deploy behind HTTPS with a production WSGI server, set COOKIE_SECURE=1, and keep MySQL private. localhost on a phone refers to that phone. The scanner library loads from a CDN and needs internet. Do not expose Flask's development server publicly.

Test checklist: register two users, sign in again, scan valid and invalid codes, repeat a scan, complete a trail, redeem a reward twice, confirm isolation between accounts. Query analytics.sql in Workbench. No migration of old browser accounts. Static QR codes can be copied; they do not prove physical presence. Rewards and checkpoints are pilot examples. No offline mode, GPS, email verification, password reset, or production rate limiting yet. Use test credentials and consent for data collection.
