import os
import json
import requests
import numpy as np
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from PIL import Image
import io

app = Flask(__name__)
CORS(app)

TF_SERVING_URL = os.environ.get('TF_SERVING_URL', 'http://tf-serving:8501/v1/models/style_transfer:predict')

def prepare_image(image_bytes, target_size=(256, 256)):
    """Convert bytes to numpy array, resize, and normalize."""
    img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
    img = img.resize(target_size)
    img_array = np.array(img)
    img_array = img_array.astype(np.float32) / 255.0
    img_array = np.expand_dims(img_array, axis=0) # Add batch dimension
    return img_array

def postprocess_image(output_array):
    """Convert output tensor to PIL Image."""
    # Output is usually [1, height, width, 3]
    output_array = np.array(output_array)
    if output_array.ndim == 4:
        output_array = output_array[0]
    
    output_array = np.clip(output_array * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(output_array)

@app.route('/stylize', methods=['POST'])
def stylize():
    if 'content' not in request.files or 'style' not in request.files:
        return jsonify({"error": "Missing content or style image"}), 400
    
    content_file = request.files['content']
    style_file = request.files['style']
    
    try:
        # Preprocess
        content_data = prepare_image(content_file.read())
        style_data = prepare_image(style_file.read())
        
        # Prepare payload for TF Serving
        # Note: TF Serving renamed these to placeholder and placeholder_1 in the export
        payload = {
            "signature_name": "serving_default",
            "inputs": {
                "placeholder": content_data.tolist(),
                "placeholder_1": style_data.tolist()
            }
        }
        
        # Send to TF Serving
        print(f"Sending request to TF Serving at {TF_SERVING_URL}...")
        response = requests.post(TF_SERVING_URL, json=payload)
        
        if response.status_code != 200:
            print(f"TF Serving error: {response.status_code} - {response.text}")
            response.raise_for_status()
        
        # Parse result
        result = response.json()
        print(f"Received response from TF Serving. Keys: {list(result.keys())}")
        
        if 'outputs' in result:
             prediction = result['outputs']
        elif 'predictions' in result:
             prediction = result['predictions']
        else:
             # Try to find any key that looks like output
             keys = list(result.keys())
             if not keys:
                 raise Exception("Empty response from TF Serving")
             prediction = result[keys[0]]

        # Postprocess
        final_image = postprocess_image(prediction)
        
        # Return image
        img_io = io.BytesIO()
        final_image.save(img_io, 'JPEG')
        img_io.seek(0)
        
        return send_file(img_io, mimetype='image/jpeg')
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
