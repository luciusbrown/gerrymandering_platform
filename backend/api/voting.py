"""
Voting and feedback collection endpoints.
"""

from flask import Blueprint, request, jsonify
from datetime import datetime
import uuid

bp = Blueprint('voting', __name__, url_prefix='/api')

# In-memory vote storage (use database in production)
votes = []

# Mock matchups for voting game
MOCK_MATCHUPS = [
    {
        'id': 'matchup-1',
        'district_a': {'id': 'CA-13', 'state': 'CA', 'district_number': 13, 'image_url': '/images/CA-13.png', 'fairness_score': 0.75},
        'district_b': {'id': 'TX-03', 'state': 'TX', 'district_number': 3, 'image_url': '/images/TX-03.png', 'fairness_score': 0.60},
    },
    {
        'id': 'matchup-2',
        'district_a': {'id': 'NC-01', 'state': 'NC', 'district_number': 1, 'image_url': '/images/NC-01.png', 'fairness_score': 0.6},
        'district_b': {'id': 'NY-10', 'state': 'NY', 'district_number': 10, 'image_url': '/images/NY-10.png', 'fairness_score': 0.4},
    },
    {
        'id': 'matchup-3',
        'district_a': {'id': 'TX-33', 'state': 'TX', 'district_number': 33, 'image_url': '/images/TX-33.png', 'fairness_score': 0.3},
        'district_b': {'id': 'FL-20', 'state': 'FL', 'district_number': 20, 'image_url': '/images/FL-20.png', 'fairness_score': 0.7},
    },
    {
        'id': 'matchup-4',
        'district_a': {'id': 'PA-05', 'state': 'PA', 'district_number': 5, 'image_url': '/images/PA-05.png', 'fairness_score': 0.8},
        'district_b': {'id': 'OH-01', 'state': 'OH', 'district_number': 1, 'image_url': '/images/OH-01.png', 'fairness_score': 0.85},
    },
    {
        'id': 'matchup-5',
        'district_a': {'id': 'IL-06', 'state': 'IL', 'district_number': 6, 'image_url': '/images/IL-06.png', 'fairness_score': 0.58},
        'district_b': {'id': 'MD-03', 'state': 'MD', 'district_number': 3, 'image_url': '/images/MD-03.png', 'fairness_score': 0.15},
    },
    {
        'id': 'matchup-6',
        'district_a': {'id': 'WA-08', 'state': 'WA', 'district_number': 8, 'image_url': '/images/WA-08.png', 'fairness_score': 0.88},
        'district_b': {'id': 'FL-20', 'state': 'FL', 'district_number': 20, 'image_url': '/images/FL-20.png', 'fairness_score': 0.38},
    },
    {
        'id': 'matchup-7',
        'district_a': {'id': 'CO-02', 'state': 'CO', 'district_number': 2, 'image_url': '/images/CO-02.png', 'fairness_score': 0.61},
        'district_b': {'id': 'TX-33', 'state': 'TX', 'district_number': 33, 'image_url': '/images/TX-33.png', 'fairness_score': 0.45},
    },
    {
        'id': 'matchup-8',
        'district_a': {'id': 'VA-07', 'state': 'VA', 'district_number': 7, 'image_url': '/images/VA-07.png', 'fairness_score': 0.51},
        'district_b': {'id': 'CA-13', 'state': 'CA', 'district_number': 13, 'image_url': '/images/CA-13.png', 'fairness_score': 0.35},
    },
    {
        'id': 'matchup-9',
        'district_a': {'id': 'NC-01', 'state': 'NC', 'district_number': 1, 'image_url': '/images/NC-01.png', 'fairness_score': 0.25},
        'district_b': {'id': 'CA-13', 'state': 'CA', 'district_number': 13, 'image_url': '/images/CA-13.png', 'fairness_score': 0.35},
    },
    {
        'id': 'matchup-10',
        'district_a': {'id': 'MD-03', 'state': 'MD', 'district_number': 3, 'image_url': '/images/MD-03.png', 'fairness_score': 0.15},
        'district_b': {'id': 'OH-01', 'state': 'OH', 'district_number': 1, 'image_url': '/images/OH-01.png', 'fairness_score': 0.42},
    },
]


@bp.route('/matchups', methods=['GET'])
def get_matchups():
    """
    Retrieve voting matchups for the human feedback loop.
    
    Query params:
        - count: Number of matchups to return (default: 5)
        - offset: Pagination offset (default: 0)
    """
    count = request.args.get('count', 5, type=int)
    offset = request.args.get('offset', 0, type=int)
    
    # Rotate through mock matchups
    matchups = MOCK_MATCHUPS[(offset) % len(MOCK_MATCHUPS):][:count]
    
    # Hide fairness score from response to avoid cheating
    safe_matchups = []
    for m in matchups:
        safe_m = m.copy()
        safe_m['district_a'] = {k: v for k, v in m['district_a'].items() if k != 'fairness_score'}
        safe_m['district_b'] = {k: v for k, v in m['district_b'].items() if k != 'fairness_score'}
        safe_matchups.append(safe_m)
    
    return jsonify({
        'matchups': safe_matchups,
    })


@bp.route('/vote', methods=['POST'])
def submit_vote():
    """
    Record a user's vote on a district matchup.
    
    Expected JSON:
        {
            "matchup_id": "matchup-1",
            "user_vote": "fair" | "gerrymandered" | "unsure"
        }
    """
    data = request.get_json()
    
    if not data or 'matchup_id' not in data or 'district_id' not in data or 'user_vote' not in data:
        return jsonify({'error': 'Missing required fields'}), 400
    
    valid_votes = ['more_gerrymandered_absolute', 'more_gerrymandered_relative']
    if data['user_vote'] not in valid_votes:
        return jsonify({'error': f'Invalid vote. Must be one of: {valid_votes}'}), 400
    
    # Check if the user vote matches the objective metrics
    is_correct = None
    if data['user_vote'] in valid_votes:
        for m in MOCK_MATCHUPS:
            if m['id'] == data['matchup_id']:
                dist_clicked = None
                dist_other = None
                if m['district_a']['id'] == data['district_id']:
                    dist_clicked = m['district_a']
                    dist_other = m['district_b']
                elif m['district_b']['id'] == data['district_id']:
                    dist_clicked = m['district_b']
                    dist_other = m['district_a']
                else:
                    break

                is_more_gerry = dist_clicked['fairness_score'] < dist_other['fairness_score']
                is_absolutely_gerry = dist_clicked['fairness_score'] < 0.5
                
                if data['user_vote'] == 'more_gerrymandered_absolute':
                    is_correct = is_more_gerry and is_absolutely_gerry
                elif data['user_vote'] == 'more_gerrymandered_relative':
                    is_correct = is_more_gerry and not is_absolutely_gerry
                break

    # Store vote
    vote_record = {
        'id': str(uuid.uuid4()),
        'matchup_id': data['matchup_id'],
        'district_id': data['district_id'],
        'user_vote': data['user_vote'],
        'is_correct': is_correct,
        'timestamp': datetime.utcnow().isoformat(),
    }
    votes.append(vote_record)
    
    return jsonify({
        'status': 'success',
        'vote_id': vote_record['id'],
        'is_correct': is_correct,
        'message': f'Vote recorded!',
    })


@bp.route('/votes', methods=['GET'])
def get_votes():
    """
    Retrieve vote statistics (for analytics/debugging).
    """
    vote_counts = {'fair': 0, 'gerrymandered': 0, 'unsure': 0}
    for vote in votes:
        vote_counts[vote['user_vote']] += 1
    
    return jsonify({
        'total': len(votes),
        'votes_by_type': vote_counts,
    })
