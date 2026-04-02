"""
Image classification endpoints.
"""

from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import os
import uuid
import config
from services import ClassificationService, GeometryService

bp = Blueprint('classification', __name__, url_prefix='/api')

# Initialize services
classifier = ClassificationService()


def allowed_file(filename):
    """Check if file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in config.ALLOWED_EXTENSIONS


@bp.route('/classify', methods=['POST'])
def classify_district():
    """
    Accept a district map image and return gerrymandering classification.
    
    In production, this would:
    1. Run CNN inference on the image
    2. Compute geometric metrics (Reock, Convex Hull, Polsby-Popper)
    3. Return combined prediction and confidence
    """
    # Check if image file is present
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400
    
    file = request.files['image']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. PNG and JPEG only.'}), 400
    
    # Save file
    os.makedirs(config.UPLOAD_FOLDER, exist_ok=True)
    filename = secure_filename(f"{uuid.uuid4()}_{file.filename}")
    filepath = os.path.join(config.UPLOAD_FOLDER, filename)
    file.save(filepath)
    
    try:
        # Run ML inference
        cnn_result = classifier.classify_image(filepath)
        
        # Compute geometric metrics (in production, extract polygon first)
        geometric_metrics = {
            'convex_hull_ratio': 0.32,
            'reock_score': 0.21,
            'polsby_popper': 0.25,
        }
        
        return jsonify({
            'status': 'success',
            'prediction': cnn_result['prediction'],
            'confidence': cnn_result['confidence'],
            'metrics': geometric_metrics,
            'image_id': filename,
        })
    
    except Exception as e:
        return jsonify({'error': f'Classification failed: {str(e)}'}), 500
    
    finally:
        # Optionally clean up uploaded file
        # os.remove(filepath)
        pass
