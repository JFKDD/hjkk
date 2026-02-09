from flask import Flask, request, render_template, jsonify
import base64
import os

app = Flask(__name__)

if not os.path.exists('captured_faces'):
    os.makedirs('captured_faces')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    try:
        data = request.json['image']
        header, encoded = data.split(",", 1)
        data_decode = base64.b64decode(encoded)
        
        filename = f"captured_faces/user_{os.urandom(2).hex()}.png"
        with open(filename, "wb") as f:
            f.write(data_decode)
            
        return jsonify({"status": "success"}), 200
    except:
        return jsonify({"status": "error"}), 400

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
