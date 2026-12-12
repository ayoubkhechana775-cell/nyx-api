from flask import Flask, jsonify, request

app = Flask(__name__)

# المفاتيح اللي هتديها للناس (تقدر تغيرها أو تزيدها)
VALID_KEYS = ["NYX-PRO-123", "NYX-PRO-456"]

@app.route('/')
def home():
    return "Nyx Server is Running!"

# الواجهة اللي التطبيق بيبعتلها المفتاح عشان يتأكد
@app.route('/api/check_key', methods=['POST'])
def check_key():
    data = request.json
    user_key = data.get('key')
    
    if user_key in VALID_KEYS:
        return jsonify({
            "status": "success",
            "message": "Key is valid",
            "expiry": "2026-12-31"
        })
    else:
        return jsonify({
            "status": "error",
            "message": "Invalid or expired key"
        }), 403

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
