"""
Gerrymandering Identification Platform - Flask Backend

A modular backend that separates concerns into:
- API routes (api/)
- ML services (services/)
- Configuration (config.py)
"""

from flask import Flask
from flask_cors import CORS
import config
from api import create_blueprints


def create_app(config_obj=None):
    """
    Application factory for creating Flask app instances.
    
    Args:
        config_obj: Optional config object (defaults to settings in config.py)
        
    Returns:
        Flask application instance
    """
    app = Flask(__name__)
    
    # Enable CORS for frontend communication
    CORS(app)
    
    # Set configuration
    app.config['MAX_CONTENT_LENGTH'] = config.MAX_FILE_SIZE
    
    # Register blueprints for modular API routes
    blueprints = create_blueprints()
    for bp in blueprints:
        app.register_blueprint(bp)
    
    # Error handlers
    @app.errorhandler(413)
    def request_entity_too_large(error):
        """Handle file size limit exceeded"""
        from flask import jsonify
        return jsonify({
            'error': 'File too large. Maximum size is 5MB.'
        }), 413
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle internal server errors"""
        from flask import jsonify
        return jsonify({
            'error': 'An unexpected error occurred. Please try again later.'
        }), 500
    
    return app


# Create the Flask app instance
app = create_app()


if __name__ == '__main__':
    app.run(debug=config.DEBUG, host=config.HOST, port=config.PORT)
