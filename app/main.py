import os
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

# Load config từ .env
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev_key")

# Cấu hình danh sách Camera (Sau này có thể load từ Database)
CAMERAS = [
    {"id": "hanwha_01", "name": "Cổng Chính"},
    {"id": "kb_01", "name": "Sân Sau"},
    # Thêm cam...
]

@app.route('/')
def index():
    """Trang chủ: Hiển thị Grid View (Sub stream)"""
    return render_template('index.html', cameras=CAMERAS)

@app.route('/camera/<cam_id>')
def camera_detail(cam_id):
    """Trang chi tiết: Hiển thị Full View (Main stream)"""
    # Tìm tên cam
    cam = next((c for c in CAMERAS if c["id"] == cam_id), None)
    return render_template('camera_detail.html', cam=cam)

# --- PWA Configuration ---
@app.route('/manifest.json')
def manifest():
    return app.send_static_file('manifest.json')

if __name__ == '__main__':
    port = int(os.getenv("FLASK_PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)