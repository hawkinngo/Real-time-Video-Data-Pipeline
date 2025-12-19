import os
import yaml
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

# Load config từ .env
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev_key")

def load_camera_config(yaml_path="go2rtc.yaml"):
    cameras = []

    MAPPING_NAMES = {
        "hanwha_01": "Cam Chính",
        "kb_01": "Cam Quét",
        "kb_02": "Cam Bếp",
    }

    try:
        with open(yaml_path, "r") as f:
            config = yaml.safe_load(f)
            streams = config.get("streams", {})

            # Duyệt qua các stream trong config
            for stream, url in streams.items():
                if stream.endswith("_main"):
                    cam_id = stream.replace("_main", "")

                    cam_obj = {
                        "id": cam_id,
                        "name": MAPPING_NAMES.get(cam_id, cam_id),
                        "rtsp_internal": f"rtsp://127.0.0.1:8554/{stream}"
                    }

                    cameras.append(cam_obj)
    except Exception as e:
        print(f"Error go2rtc.yaml: {e}")
        return []

    return cameras

# Cấu hình danh sách Camera (Sau này có thể load từ Database)
CAMERAS = load_camera_config()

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