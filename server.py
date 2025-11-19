from flask import Flask, request, jsonify, send_file
import requests
import os

app = Flask(__name__)

@app.route('/download')
def download():
    image_url = request.args.get('url')
    if not image_url:
        return jsonify({"error": "No url provided"}), 400
    try:
        response = requests.get(image_url)
        response.raise_for_status()
    except Exception:
        return jsonify({"error": "Failed to fetch image"}), 500
    temp_filename = '/tmp/downloaded_image'
    with open(temp_filename, 'wb') as f:
        f.write(response.content)
    return send_file(temp_filename, mimetype='application/octet-stream')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
