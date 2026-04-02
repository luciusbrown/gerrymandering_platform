# Implementation Guide: Gerrymandering Identification Platform

## Overview

This document details the complete implementation of the frontend and backend for the Gerrymandering Identification Platform as specified in the design document.

## What Has Been Implemented

### ✅ Frontend (React/Vite)

#### Project Setup
- **Vite Configuration**: Fast build tool with React plugin
- **Tailwind CSS**: Rapid UI development with utility classes
- **Path Aliases**: `@/` points to `src/` for cleaner imports
- **Development Server**: Auto-reload with Vite
- **Production Build**: Optimized bundling

#### State Management (Zustand)
Three independent, scoped stores:

1. **`useAnalysisStore`**
   - File selection and upload
   - Classification results
   - Loading and error states
   - Rate limiting (1 second between uploads)

2. **`useGameStore`**
   - Matchup queue and current index
   - Vote submission
   - Pre-fetching logic (loads 5 ahead)
   - Crowdsourced vote tracking

3. **`useMapStore`**
   - Selected district
   - District detail panel
   - Loading states

#### Components

**1. MapExplorer.jsx** (`/map`)
- Interactive Mapbox GL map rendering vector tiles
- Click-to-select district polygons
- Color-coded fairness scores (red → gerrymandered, green → fair)
- Legend and instructions

**2. DistrictDetailView.jsx**
- Side panel triggered by district selection
- Displays:
  - District ID and location
  - Fairness score with color indicator
  - Reock Score, Convex Hull Ratio, Polsby-Popper
  - CNN prediction and confidence
- Loading skeleton while fetching

**3. AnalysisDashboard.jsx** (`/analyze`)
- Two-column layout (upload + results)
- Loading states and empty states
- Error display with dismissal

**4. ImageUploader.jsx**
- Drag-and-drop zone
- File type validation (PNG, JPEG)
- File size validation (max 5MB)
- Visual feedback during upload
- Rate limiting message

**5. ResultsDisplay.jsx**
- CNN prediction with confidence score
- Metric cards with progress bars
- Color coding based on metric values
- Explanatory tooltips

**6. VotingArena.jsx** (`/game`)
- Two district cards side-by-side
- Vote buttons (Fair, Gerrymandered, Unsure)
- Progress bar showing matchup progress
- Matchup counter
- Pre-fetching next 5 matchups on load
- Optimistic UI updates (vote processed immediately)
- End screen when matchups exhausted

**7. ErrorAlert.jsx**
- Reusable error banner
- Dismissible
- Warning icon

**8. App.jsx**
- React Router with three main routes
- Navigation bar with links
- Home page with feature overview

#### API Client (api/client.js)
- Axios instance with 30-second timeout
- Error interceptor for graceful degradation
- Functions:
  - `classifyDistrict(file)` - POST to `/api/classify`
  - `submitVote(matchupId, vote)` - POST to `/api/vote`
  - `getDistrict(districtId)` - GET `/api/district/:id`
  - `getMatchups(count)` - GET `/api/matchups?count=count`
- Error types: SERVER_ERROR, TIMEOUT, UNKNOWN

#### Styling
- Tailwind CSS with custom configuration
- Responsive breakpoints (mobile-first)
- Color palette: blue, purple, green, red, amber
- Consistent spacing and typography
- Loading animations (spinning borders)
- Hover states for interactivity

### ✅ Backend (Flask)

#### Project Setup
- Flask application with CORS enabled
- File upload handling (max 5MB)
- Development mode with auto-reload
- Organized route handlers

#### API Endpoints

**Health & Status**
- `GET /api/health` - Server status check

**Districts**
- `GET /api/district/<id>` - Get specific district metrics
- `GET /api/districts` - List districts with optional filtering by state or fairness range

**Classification**
- `POST /api/classify` - Accept image upload and return prediction
  - Input: FormData with image file
  - Output: Prediction, confidence, geometric metrics
  - Validation: File type, file size, required fields
  - Error handling: 400 (bad file), 413 (too large), 500 (processing error)

**Voting/Feedback**
- `GET /api/matchups` - Retrieve voting matchups (pagination support)
- `POST /api/vote` - Record user vote on matchup
- `GET /api/votes` - Vote statistics (admin endpoint)

#### Mock Data
- 3 sample districts (CA-13, TX-03, NC-01) with realistic metrics
- 3 sample matchups for voting game
- In-memory vote storage (ready to replace with database)

#### Error Handling
- 400: Bad requests (missing files, invalid votes)
- 404: Not found (district doesn't exist)
- 413: File too large
- 500: Server errors with graceful messages

## Architecture Decisions

### Why This Stack?

**Frontend: React + Vite**
- React provides component-based architecture
- Vite offers fast development experience (no webpack complexity)
- Hot module replacement for instant feedback

**Styling: Tailwind CSS**
- Rapid iteration without custom CSS files
- Small production bundle
- Consistent design system
- Easy responsiveness with responsive prefixes

**Maps: react-map-gl**
- Industry-standard Mapbox GL JS
- Handles 435 districts smoothly with vector tiles
- WebGL rendering at 60fps
- Mapbox account provides tile hosting

**State: Zustand**
- Minimal boilerplate vs Redux
- Perfect for scoped feature states
- Lightweight library

**Backend: Flask**
- Lightweight and fast
- Minimal dependencies
- Quick to prototype
- Easy to expand with extensions (SQLAlchemy, Celery)

## Performance Optimizations

### Frontend
1. **Vector Tiles**: Districts served as Mapbox tiles (not raw GeoJSON)
2. **Pre-fetching**: Voting game loads next 5 matchups while user voting
3. **Lazy Loading**: Route-based code splitting with React Router
4. **Optimistic Updates**: Vote UI updates immediately while submission happens async
5. **Skeleton Loaders**: Shows content shape while loading

### Backend
1. **File Validation**: Early return if file invalid
2. **Mock Data**: Fast responses during development (no DB queries)
3. **Stateless**: Each request independent (scalable)

## Security Considerations

### Current Implementation
- **CORS**: Enabled for development (`flask-cors`)
- **File Validation**: File type and size checks
- **Input Sanitization**: `werkzeug.security.secure_filename()`
- **Rate Limiting**: Frontend enforces 1-second cooldown

### Production Requirements (Not Yet Implemented)
- API authentication (JWT, OAuth)
- HTTPS only
- Rate limiting middleware (Flask-Limiter)
- CSRF protection
- SQL injection prevention (use ORM)
- XSS prevention (React handles this)
- Cloud file storage (not local filesystem)
- Request size limits

## Testing Strategy

### Frontend Testing (Can Be Added)
```bash
npm install --save-dev vitest @testing-library/react @testing-library/user-event

# Test files would go in src/**/*.test.jsx
```

### Backend Testing (Can Be Added)
```bash
pip install pytest pytest-cov

# Test files would go in tests/
# Run: pytest --cov=app
```

## Database Integration (Future)

When ready to add persistence:

```python
# Backend: pip install flask-sqlalchemy

from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy(app)

class District(db.Model):
    id = db.Column(db.String, primary_key=True)
    state = db.Column(db.String)
    fairness_score = db.Column(db.Float)
    # ... other fields
```

## ML Integration (Future)

For actual CNN inference:

```python
# Load model at startup
import torch
model = torch.load('trained_model.pt')
model.eval()

# In classification endpoint
@app.route('/api/classify', methods=['POST'])
def classify():
    # ... file handling ...
    
    # Preprocess image
    img = Image.open(filepath)
    img_tensor = transform(img).unsqueeze(0)
    
    # Inference
    with torch.no_grad():
        prediction = model(img_tensor)
    
    # Extract metrics
    confidence = torch.softmax(prediction, dim=1)[0, 1].item()
    # ... compute geometric metrics ...
    
    return jsonify(result)
```

## Deployment Guide

### Frontend Deployment (Netlify Example)

```bash
cd frontend
npm run build
# Upload dist/ folder to Netlify
# Set environment variable: REACT_APP_MAPBOX_TOKEN
```

### Backend Deployment (Heroku Example)

```bash
# Create Procfile
echo "web: gunicorn app:app" > Procfile

# Push to Heroku
heroku create your-app-name
git push heroku main

# Set environment variables
heroku config:set FLASK_ENV=production
```

## File Structure Reference

```
senior_thesis_code/
├── README.md                          # Project overview
├── frontend/
│   ├── .gitignore
│   ├── .eslintrc.json                 # Linting rules
│   ├── .prettierrc.json               # Code formatting
│   ├── .env.example                   # Environment template
│   ├── vite.config.js                 # Vite configuration with aliases
│   ├── tailwind.config.js             # Tailwind customization
│   ├── postcss.config.js              # PostCSS for Tailwind
│   ├── package.json                   # Dependencies
│   ├── index.html                     # HTML entry point
│   ├── README.md                      # Frontend documentation
│   └── src/
│       ├── index.css                  # Global styles
│       ├── main.jsx                   # React entry
│       ├── App.jsx                    # Main app component
│       ├── api/
│       │   └── client.js              # Axios API client
│       ├── store/
│       │   └── index.js               # Zustand stores
│       └── components/
│           ├── MapExplorer.jsx
│           ├── DistrictDetailView.jsx
│           ├── AnalysisDashboard.jsx
│           ├── ImageUploader.jsx
│           ├── ResultsDisplay.jsx
│           ├── VotingArena.jsx
│           └── ErrorAlert.jsx
│
└── backend/
    ├── .gitignore
    ├── app.py                         # Flask application
    ├── requirements.txt               # Python dependencies
    ├── README.md                      # Backend documentation
    └── uploads/                       # User-uploaded files
```

## Next Steps

### Immediate (Week 1)
1. Test both frontend and backend
2. Set up Mapbox token and test map rendering
3. Test image upload flow
4. Test voting game flow

### Short Term (Week 2-3)
1. Add comprehensive error logging
2. Implement database for persistent storage
3. Set up CI/CD pipeline
4. Add unit and integration tests

### Medium Term (Month 2)
1. Integrate real CNN model
2. Deploy to staging environment
3. User testing and UI refinements
4. Add analytics tracking

### Long Term (Month 3+)
1. Production deployment
2. Scale database and backend
3. Monitor performance and errors
4. Iterate on fairness metrics

## Troubleshooting

### Frontend won't start
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

### Can't reach API from frontend
- Check backend is running on port 5000
- Check proxy in `vite.config.js`
- Check CORS headers in response
- Check browser console for actual errors

### Map not rendering
- Verify Mapbox token is valid
- Check Mapbox account has tiles created
- Ensure `mapbox://` URL is correct in Source component

## Support

For questions about specific components or features, check:
- [frontend/README.md](frontend/README.md)
- [backend/README.md](backend/README.md)
- Comments in code files
- Component PropTypes/JSDoc comments

---

**Last Updated**: March 5, 2026
**Implementation Status**: ✅ Complete (Design Document)
