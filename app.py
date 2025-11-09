from flask import Flask, render_template, request, send_file, redirect, url_for, flash
import qrcode
import io
import base64
import os

app = Flask(__name__)
# Secret key from environment variable for security
app.secret_key = os.environ.get('SECRET_KEY', 'dev')

# Add security headers
@app.after_request
def add_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response


def generate_qr_bytes(data: str, box_size: int = 10, border: int = 4) -> bytes:
    """Generate a PNG QR image as bytes for the provided data."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf.read()


@app.route('/', methods=['GET', 'POST'])
def index():
    qr_b64 = None
    text = ''
    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        if not text:
            flash('Please enter text or URL to generate a QR code.')
            return redirect(url_for('index'))
        png = generate_qr_bytes(text)
        qr_b64 = base64.b64encode(png).decode('ascii')
    return render_template('index.html', qr_b64=qr_b64, text=text)


@app.route('/download', methods=['POST'])
def download():
    """Receive a base64 image from the form and send it as a downloadable PNG file."""
    img_b64 = request.form.get('img_base64')
    filename = request.form.get('filename') or 'qrcode.png'
    if not img_b64:
        flash('No image to download.')
        return redirect(url_for('index'))
    try:
        img_bytes = base64.b64decode(img_b64)
    except Exception:
        flash('Invalid image data.')
        return redirect(url_for('index'))
    return send_file(io.BytesIO(img_bytes), mimetype='image/png', as_attachment=True, download_name=filename)


# No login routes — application is public


if __name__ == '__main__':
    # In production, these will be set by the hosting platform
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    app.run(host=host, port=port, debug=debug)
