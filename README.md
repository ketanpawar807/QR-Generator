# QR Code Generator (Flask)

Small demo app (HTML + CSS frontend, Python Flask backend) to generate QR codes from any text/URL and download them as PNG.

Prerequisites
- Python 3.8+
- Windows PowerShell (examples below)

Quick start (PowerShell)

```powershell
# create and activate venv
python -m venv .venv; .\.venv\Scripts\Activate

# install deps
pip install -r requirements.txt

# run app
python app.py

# open http://127.0.0.1:5000 in your browser
```

How it works
- Enter text or a URL in the input and click Generate.
- The server generates a PNG QR image and returns it embedded as a base64 data URI so it displays instantly on the same page.
- Click Download to POST the base64 image back to the server which responds with an attachment download.

Notes
- This project uses a development secret key in `app.py`. For production set `FLASK_SECRET_KEY` (or set `app.secret_key`) to a secure value and run behind a production WSGI server.
- The `requirements.txt` includes `qrcode` and `Pillow`.

If you want, I can add a small unit test or Dockerfile next.
