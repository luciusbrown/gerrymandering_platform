"""
District exploration endpoints.
"""

from flask import Blueprint, jsonify, request

bp = Blueprint('districts', __name__, url_prefix='/api')

# Mock districts data
MOCK_DISTRICTS = {
    'CA-13': {
        'id': 'CA-13',
        'state': 'CA',
        'district_number': 13,
        'fairness_score': 0.35,
        'reock_score': 0.18,
        'convex_hull_ratio': 0.35,
        'polsby_popper': 0.22,
        'cnn_prediction': 'Gerrymandered',
        'cnn_confidence': 0.92,
    },
    'TX-03': {
        'id': 'TX-03',
        'state': 'TX',
        'district_number': 3,
        'fairness_score': 0.72,
        'reock_score': 0.68,
        'convex_hull_ratio': 0.71,
        'polsby_popper': 0.65,
        'cnn_prediction': 'Fair',
        'cnn_confidence': 0.88,
    },
    'NC-01': {
        'id': 'NC-01',
        'state': 'NC',
        'district_number': 1,
        'fairness_score': 0.25,
        'reock_score': 0.12,
        'convex_hull_ratio': 0.28,
        'polsby_popper': 0.15,
        'cnn_prediction': 'Gerrymandered',
        'cnn_confidence': 0.95,
    },
}


@bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    from datetime import datetime
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
    })


@bp.route('/district/<district_id>', methods=['GET'])
def get_district(district_id):
    """
    Retrieve detailed metrics for a specific district.
    """
    if district_id not in MOCK_DISTRICTS:
        return jsonify({'error': 'District not found'}), 404
    
    return jsonify(MOCK_DISTRICTS[district_id])


@bp.route('/districts', methods=['GET'])
def list_districts():
    """
    List all available districts with summary metrics.
    
    Query params:
        - state: Filter by state code (e.g., 'CA')
        - fairness_min: Minimum fairness score (0-1)
        - fairness_max: Maximum fairness score (0-1)
    """
    districts = list(MOCK_DISTRICTS.values())
    
    # Filter by state if provided
    state = request.args.get('state')
    if state:
        districts = [d for d in districts if d['state'] == state]
    
    # Filter by fairness score range
    fair_min = request.args.get('fairness_min', type=float)
    fair_max = request.args.get('fairness_max', type=float)
    
    if fair_min is not None:
        districts = [d for d in districts if d['fairness_score'] >= fair_min]
    if fair_max is not None:
        districts = [d for d in districts if d['fairness_score'] <= fair_max]
    
    return jsonify({
        'count': len(districts),
        'districts': districts,
    })
