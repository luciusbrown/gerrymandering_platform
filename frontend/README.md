# Gerrymandering Identification Platform - Frontend

A modern React SPA for exploring congressional districts, analyzing district maps for gerrymandering, and crowdsourcing fairness data.

## Architecture Overview

### Tech Stack
- **Framework**: React 18 + Vite
- **Styling**: Tailwind CSS
- **Maps**: react-map-gl (Mapbox GL JS)
- **State Management**: Zustand
- **API Client**: Axios with error handling
- **Routing**: React Router v6

### Project Structure

```
src/
├── components/
│   ├── MapExplorer.jsx          # Interactive district map view
│   ├── DistrictDetailView.jsx   # Side panel with district metrics
│   ├── AnalysisDashboard.jsx    # Upload and analysis interface
│   ├── ImageUploader.jsx        # Drag-and-drop image upload
│   ├── ResultsDisplay.jsx       # ML prediction results
│   ├── VotingArena.jsx          # Voting game interface
│   └── ErrorAlert.jsx           # Reusable error component
├── store/
│   └── index.js                 # Zustand state stores
├── api/
│   └── client.js                # Axios API client
├── App.jsx                      # Main app with routing
├── main.jsx                     # React entry point
└── index.css                    # Global styles
```

## Getting Started

### Prerequisites
- Node.js 16+ and npm/yarn

### Installation

```bash
cd frontend
npm install
```

### Configuration

Set your Mapbox token in `.env.local`:

```
REACT_APP_MAPBOX_TOKEN=your_mapbox_token_here
```

### Development

```bash
npm run dev
```

The app will start on `http://localhost:3000` and proxy API requests to `http://localhost:5000`.

### Production Build

```bash
npm run build
npm run preview
```

## Features

### 1. Map Explorer (`/map`)
- Interactive map rendering 435 congressional districts using Mapbox vector tiles
- Click districts to view detailed metrics (Reock Score, Convex Hull Ratio, CNN prediction)
- Color-coded fairness scores (red = likely gerrymandered, green = fair)
- Responsive side panel with district details

### 2. Analysis Dashboard (`/analyze`)
- Drag-and-drop image upload with client-side validation
- Supports PNG/JPEG up to 5MB
- Real-time loading UI with skeleton loaders
- Displays ML prediction confidence + geometric metrics
- Rate limiting (1 second between uploads)
- Graceful error handling for backend failures

### 3. Voting Arena (`/game`)
- Side-by-side district comparison interface
- Vote: Fair, Gerrymandered, or Unsure
- Pre-fetches next 5 matchups for snappy UX
- Asynchronous vote submission masked by immediate UI update
- Progress bar and matchup counter
- Crowdsources fairness labels for model training

## API Contract

The frontend expects the following JSON responses from the Python backend:

### POST `/api/classify`
**Request**: FormData with image file
**Response**:
```json
{
  "status": "success",
  "prediction": "Gerrymandered",
  "confidence": 0.92,
  "metrics": {
    "convex_hull_ratio": 0.35,
    "reock_score": 0.18
  }
}
```

### GET `/api/district/:id`
**Response**:
```json
{
  "id": "CA-13",
  "fairness_score": 0.35,
  "reock_score": 0.18,
  "convex_hull_ratio": 0.35,
  "polsby_popper": 0.22,
  "cnn_prediction": "Gerrymandered",
  "cnn_confidence": 0.92
}
```

### GET `/api/matchups?count=5`
**Response**:
```json
{
  "matchups": [
    {
      "id": "matchup-1",
      "district_a": {
        "id": "CA-13",
        "image_url": "...",
        "state": "CA",
        "district_number": 13
      },
      "district_b": { ... }
    }
  ]
}
```

### POST `/api/vote`
**Request**:
```json
{
  "matchup_id": "matchup-1",
  "user_vote": "gerrymandered"
}
```

## Error Handling

The application implements robust error handling:

- **Server Errors (500/504)**: User-friendly fallback message
- **Timeout Errors**: Connection check suggestion
- **Network Errors**: Graceful degradation
- **Validation Errors**: Client-side file validation before upload
- **Rate Limiting**: 1-second cooldown between image uploads

## Performance Considerations

- **Vector Tiles**: Districts served as Mapbox vector tiles, not raw GeoJSON
- **Pre-fetching**: Voting game pre-fetches next 5 matchups
- **Lazy Loading**: Images loaded on demand
- **Code Splitting**: Route-based code splitting via React Router
- **Optimistic Updates**: Vote UI updates immediately, submission happens async

## Development Notes

### State Management with Zustand

Three independent stores manage feature-specific state:

1. **`useAnalysisStore`**: File upload, classification results, loading states
2. **`useGameStore`**: Matchup queue, votes, pre-fetching logic
3. **`useMapStore`**: Selected district, detail panel state

### Styling Convention

- Tailwind CSS for all styling
- Responsive design (mobile-first)
- Custom colors used sparingly
- Dark mode not currently supported

## Future Enhancements

- [ ] Dark mode support
- [ ] Mobile app version
- [ ] District comparison features
- [ ] Export analysis reports
- [ ] User authentication
- [ ] Persistent vote history
- [ ] Advanced filtering on map
