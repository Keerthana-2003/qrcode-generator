# main.py
import os
import io
import logging
from datetime import datetime
from flask import Flask, request, send_file, jsonify
import qrcode

# Config
QR_DIR = os.environ.get("QR_DIR", "qr_codes")
LOG_DIR = os.environ.get("LOG_DIR", "logs")
DEFAULT_URL = os.environ.get("DEFAULT_URL", "https://github.com/kaw393939")
PORT = int(os.environ.get("PORT", 8080))

# Ensure directories exist
os.makedirs(QR_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# Logging
logfile = os.path.join(LOG_DIR, "app.log")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(logfile),
        logging.StreamHandler()
    ],
)

app = Flask(__name__)

@app.route("/")
def index():
    return (
        "<h2>QR Code Generator</h2>"
        "<p>Generate: <code>/generate?url=&lt;URL&gt;</code></p>"
        "<p>Example: <a href='/generate?url=https://www.njit.edu'>/generate?url=https://www.njit.edu</a></p>"
    )

@app.route('/generate', methods=['GET'])
def generate_qr():
    url = request.args.get('url')
    if not url:
        return jsonify({"error": "URL is missing"}), 400

    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    filename = "qrcode.png"
    filepath = os.path.join("qr_codes", filename)
    img.save(filepath)

    return send_file(
        filepath,
        mimetype="image/png",
        as_attachment=True,
        download_name="qrcode.png"   # ← FIXED HERE
    )


if __name__ == "__main__":
    logging.info(f"Starting QR Code Generator on port {PORT}")
    app.run(host="0.0.0.0", port=PORT)
