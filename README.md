# Gerrymandering Identification Platform

A comprehensive web application for exploring, analyzing, and voting on congressional districts to identify gerrymandering.

**Status**: Proposed (Design Document Implementation)

**Lead Engineer**: Lucius Brown

## Project Overview

This platform provides three distinct user experiences:

### 1. **Map Explorer** (`/map`)
An interactive map displaying all 435 congressional districts with color-coded fairness scores. Users can click districts to view geometric metrics and ML predictions.

### 2. **Analysis Dashboard** (`/analyze`)
A tool for uploading district maps and analyzing them using a combination of CNN image classification and geometric algorithms (Reock Score, Convex Hull Ratio, Polsby-Popper).

### 3. **Voting Arena** (`/game`)
A gamified interface where users vote on district pairs (fair vs. gerrymandered) to crowdsource training data for fairness detection models.

## Quick Start

### Prerequisites
- Node.js 16+ and npm/yarn
- Python 3.8+ and pip
- Mapbox account (free tier available)

### 1. Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with your Mapbox token
npm run dev
```

Frontend runs on `http://localhost:3000`

### 2. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Backend runs on `http://localhost:5000`

The frontend automatically proxies API requests to the backend.

## Architecture

### Tech Stack

**Frontend:**
- React 18 with Vite
- Tailwind CSS for styling
- react-map-gl for map rendering
- Zustand for state management
- Axios for API calls
- React Router for navigation

**Backend:**
- Flask for HTTP API
- Flask-CORS for cross-origin requests
- Mock data for development (replace with real ML/DB in production)

### Project Structure

```
senior_thesis_code/
├── frontend/
│   ├── src/
│   │   ├── components/         # React components
│   │   ├── store/              # Zustand state management
│   │   ├── api/                # Axios API client
│   │   ├── App.jsx             # Main app with routing
│   │   └── index.css           # Global styles
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── README.md
│
└── backend/
    ├── app.py                  # Flask application
    ├── requirements.txt        # Python dependencies
    ├── uploads/                # User-uploaded images
    └── README.md
```

## API Contract

The frontend and backend communicate via a well-defined JSON API. See individual README files for detailed endpoint documentation.

### Key Endpoints

**Districts**
- `GET /api/district/<id>` - District details
- `GET /api/districts` - List districts with filters

**Classification**
- `POST /api/classify` - Upload and analyze a district

**Voting**
- `GET /api/matchups` - Get voting matchups
- `POST /api/vote` - Submit a vote
- `GET /api/votes` - Get vote statistics

## Design Principles

### Performance
- Vector tiles instead of raw GeoJSON for map rendering
- Pre-fetching next matchups in voting game
- Client-side image validation before upload
- Optimistic UI updates for better perceived performance

### User Experience
- Responsive design (mobile-friendly)
- Graceful error handling with user-friendly messages
- Loading states with skeleton screens
- Rate limiting to prevent spam

### Scalability
- Separation of concerns (three independent feature stores)
- Stateless API endpoints
- Ready for database integration
- ML inference externalized from frontend

### Accessibility
- Semantic HTML structure
- Keyboard navigation support (via React Router)
- Clear color contrast ratios
- Alt text for all images

## Features Implemented

### Frontend
- [x] Map explorer with vector tile rendering
- [x] District detail panel with metrics
- [x] Image upload with drag-and-drop
- [x] Results display with metric visualizations
- [x] Voting game with pre-fetching
- [x] Error handling and loading states
- [x] Navigation between features
- [x] Responsive design

### Backend
- [x] Flask API with CORS
- [x] District endpoints (list, get)
- [x] Classification endpoint
- [x] Voting endpoints
- [x] File upload handling
- [x] Mock data
- [x] Error handling

## Next Steps for Production

### Short Term
1. Integrate real CNN model for image classification
2. Set up PostgreSQL database for persistent storage
3. Implement user session management
4. Add API authentication

### Medium Term
1. Deploy frontend to Netlify/Vercel
2. Deploy backend to AWS/GCP with auto-scaling
3. Set up CI/CD pipeline
4. Add comprehensive error logging (Sentry)

### Long Term
1. Mobile app version
2. Advanced district comparison features
3. Report generation and export
4. Community features (user profiles, comments)
5. Model improvement pipeline from crowdsourced votes

## Development Workflow

### Making Changes

1. **Frontend**
   ```bash
   cd frontend
   npm run dev
   # Edit components, Tailwind CSS updates automatically
   ```

2. **Backend**
   ```bash
   cd backend
   source venv/bin/activate
   python app.py
   # Flask reloads on file changes
   ```

3. **Testing**
   ```bash
   # Frontend - would add Jest/Vitest
   npm test
   
   # Backend - would add pytest
   pytest
   ```

### Code Style
- Frontend: Prettier + ESLint (can be added)
- Backend: Black + Flake8 (can be added)

## Documentation

- [Frontend README](frontend/README.md) - Component details, state management
- [Backend README](backend/README.md) - API endpoints, database schema
- [Design Document](#design-principles) - Architecture and decisions

## Contributing

When making changes, ensure:
1. Code follows project conventions
2. Error cases are handled gracefully
3. UI updates are responsive and accessible
4. API contracts remain consistent between frontend/backend

## Contact

**Lead Engineer**: Lucius Brown

For questions about the design or implementation, refer to the design document included in the project specification.

## License

This is a senior thesis project. Usage rights TBD.
