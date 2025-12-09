from flask import Flask, render_template, request, jsonify
import subprocess, shlex, os, json

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/run', methods=['POST'])
def run_pipeline():
    data = request.json
    channel = data.get('channel')
    caption = data.get('caption','Auto Upload')
    if not channel:
        return jsonify({'status':'error','message':'channel missing'}), 400
    # Run backend pipeline as subprocess to avoid blocking gunicorn thread
    cmd = f"python backend/main.py {shlex.quote(channel)} {shlex.quote(caption)}"
    proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    # stream first lines
    output_lines = []
    for _ in range(200):
        line = proc.stdout.readline()
        if not line:
            break
        output_lines.append(line.strip())
    return jsonify({'status':'started','log': output_lines})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
