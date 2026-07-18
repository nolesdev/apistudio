from flask import Flask, request, jsonify, send_from_directory
import os
import proxy

app = Flask(__name__, static_folder="../frontend")

@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('../frontend', path)

@app.route('/api/proxy', methods=['POST'])
def proxy_request():
    data = request.json
    response = proxy.execute_request(data)
    return jsonify(response)

if __name__ == '__main__':
    app.run(port=3141, debug=True)
