import os
import secrets
import subprocess
import tempfile
import base64
from flask import Flask, render_template, request, send_file, jsonify

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(32))
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

generated_files = {}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    file = request.files.get('image')
    title = request.form.get('title', '').strip()
    shadow = request.form.get('shadow', '0.6')
    
    if not file or file.filename == '':
        return jsonify({'error': 'No image file selected'}), 400
    
    if not title:
        return jsonify({'error': 'Library title is required'}), 400
    
    temp_input = tempfile.mktemp(suffix='.png')
    temp_output = tempfile.mktemp(suffix='.png')
    
    try:
        file.save(temp_input)
        
        cmd = [
            'jellyfin-tools', 'cover', 'create',
            '--image', temp_input,
            '--title', title,
            '--shadow', shadow,
            '--destination', temp_output
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if result.returncode != 0:
            return jsonify({'error': result.stderr}), 500
        
        with open(temp_output, 'rb') as f:
            image_data = base64.b64encode(f.read()).decode('utf-8')
        
        file_id = secrets.token_hex(16)
        generated_files[file_id] = {
            'path': temp_output,
            'filename': f"{title.replace(' ', '_')}_cover.png"
        }
        
        os.remove(temp_input)
        
        return jsonify({
            'success': True,
            'image': f'data:image/png;base64,{image_data}',
            'file_id': file_id
        })
        
    except Exception as e:
        for f in [temp_input, temp_output]:
            try:
                os.remove(f)
            except:
                pass
        return jsonify({'error': str(e)}), 500


@app.route('/download/<file_id>')
def download(file_id):
    if file_id not in generated_files:
        return 'File not found', 404
    
    file_info = generated_files[file_id]
    return send_file(file_info['path'], as_attachment=True, download_name=file_info['filename'])


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
