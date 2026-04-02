# Gerrymandering Identification Platform - Backend

A Flask API server implementing the gerrymandering detection backend. This server provides:

1. **District Data API**: Retrieve district metrics and fairness scores
2. **Classification API**: Accept user-uploaded district maps and return ML predictions
3. **Voting API**: Collect human feedback for model training

## Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
cd backend
pip install -r requirements.txt
```

### Running the Server

```bash
python app.py
```

The server will start on `http://localhost:5000`. The frontend (running on port 3000) will automatically proxy API requests to this server.

## API Endpoints

### Health & Status

#### GET `/api/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-03-05T12:34:56.789Z"
}
```

### Districts

#### GET `/api/district/<district_id>`
Retrieve detailed metrics for a specific district.

**Response:**
```json
{
  "id": "CA-13",
  "state": "CA",
  "district_number": 13,
  "fairness_score": 0.35,
  "reock_score": 0.18,
  "convex_hull_ratio": 0.35,
  "polsby_popper": 0.22,
  "cnn_prediction": "Gerrymandered",
  "cnn_confidence": 0.92
}
```

#### GET `/api/districts`
List all districts with optional filtering.

**Query Parameters:**
- `state`: Filter by state code (e.g., 'CA')
- `fairness_min`: Minimum fairness score (0-1)
- `fairness_max`: Maximum fairness score (0-1)

**Response:**
```json
{
  "count": 435,
  "districts": [...]
}
```

### Classification

#### POST `/api/classify`
Submit a district map image for analysis.

**Request:**
- Content-Type: `multipart/form-data`
- Field: `image` (PNG or JPEG, max 5MB)

**Response:**
```json
{
  "status": "success",
  "prediction": "Gerrymandered",
  "confidence": 0.87,
  "metrics": {
    "convex_hull_ratio": 0.32,
    "reock_score": 0.21,
    "polsby_popper": 0.25
  },
  "image_id": "uuid_filename.jpg"
}
```

**Error Cases:**
- 400: No image provided or invalid file type
- 413: File size exceeds 5MB
- 500: Server error during processing

### Voting/Feedback

#### GET `/api/matchups`
Retrieve voting matchups for human feedback collection.

**Query Parameters:**
- `count`: Number of matchups to return (default: 5)
- `offset`: Pagination offset (default: 0)

**Response:**
```json
{
  "matchups": [
    {
      "id": "matchup-1",
      "district_a": {
        "id": "CA-13",
        "state": "CA",
        "district_number": 13,
        "image_url": "https://..."
      },
      "district_b": {
        "id": "TX-03",
        "state": "TX",
        "district_number": 3,
        "image_url": "https://..."
      }
    }
  ]
}
```

#### POST `/api/vote`
Record a user's vote on a district matchup.

**Request:**
```json
{
  "matchup_id": "matchup-1",
  "user_vote": "fair"
}
```

**Valid Vote Values:**
- `"fair"`: User considers district fair
- `"gerrymandered"`: User considers district gerrymandered
- `"unsure"`: User is uncertain

**Response:**
```json
{
  "status": "success",
  "vote_id": "uuid",
  "message": "Vote recorded: fair"
}
```

#### GET `/api/votes`
Retrieve vote statistics (for admin/analytics).

**Response:**
```json
{
  "total": 1500,
  "votes_by_type": {
    "fair": 450,
    "gerrymandered": 900,
    "unsure": 150
  }
}
```

## Architecture Notes

### Current Implementation
- Mock data for districts and matchups
- In-memory vote storage
- File upload to local `uploads/` directory
- CORS enabled for development

### Production Considerations

To make this production-ready:

1. **Database Integration**
   - Replace in-memory storage with PostgreSQL/MongoDB
   - Store district metrics, images, and votes persistently
   - Implement user session management

2. **ML Pipeline**
   - Integrate actual CNN model for image classification
   - Load pre-trained weights at startup
   - Implement inference batching for performance
   - Add model versioning and A/B testing

3. **File Storage**
   - Use cloud storage (S3, GCS) instead of local filesystem
   - Implement image resizing and optimization
   - Add virus scanning for user uploads

4. **Scalability**
   - Use async workers (Celery) for long-running tasks
   - Implement caching (Redis) for district queries
   - Add rate limiting and DDoS protection
   - Deploy with Gunicorn/uWSGI

5. **Monitoring & Logging**
   - Structured logging (ELK stack)
   - Error tracking (Sentry)
   - Performance monitoring (New Relic)
   - Analytics pipeline for votes and model feedback

6. **Security**
   - API key authentication
   - Input validation and sanitization
   - HTTPS only
   - CORS configuration per environment

## Development

### Testing

```bash
# Run API tests (create tests/ directory)
pytest tests/
```

### Code Quality

```bash
# Format code
black app.py

# Lint code
flake8 app.py
```

## File Structure

```
backend/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── uploads/            # User-uploaded images (git-ignored)
└── README.md           # This file
```

## Environment Variables

For production deployment, set these environment variables:

```bash
FLASK_ENV=production
FLASK_DEBUG=False
UPLOADS_FOLDER=/var/uploads
DATABASE_URL=postgresql://...
MAPBOX_TOKEN=...
```

## Future Features

- [ ] Batch image uploads
- [ ] WebSocket support for real-time voting updates
- [ ] Export aggregated fairness reports
- [ ] Admin dashboard for vote analytics
- [ ] Model retraining pipeline
- [ ] GraphQL API support
- [ ] API documentation (Swagger/OpenAPI)
