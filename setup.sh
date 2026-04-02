#!/bin/bash
# Quick start script for Gerrymandering Identification Platform

set -e

echo "🗳️  Gerrymandering Identification Platform - Setup"
echo "=================================================="
echo ""

# Check prerequisites
echo "Checking prerequisites..."
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 16+"
    exit 1
fi

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

echo "✅ Prerequisites found (Node.js $(node --version), Python $(python3 --version))"
echo ""

# Setup Frontend
echo "📦 Setting up Frontend..."
cd frontend
if [ ! -d "node_modules" ]; then
    npm install
    echo "✅ Frontend dependencies installed"
else
    echo "✅ Frontend dependencies already installed"
fi

if [ ! -f ".env.local" ]; then
    cp .env.example .env.local
    echo "⚠️  Created .env.local - please add your Mapbox token"
    echo "   Edit frontend/.env.local and set REACT_APP_MAPBOX_TOKEN"
else
    echo "✅ .env.local already exists"
fi

cd ..
echo ""

# Setup Backend
echo "🐍 Setting up Backend..."
cd backend

if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

source venv/bin/activate
pip install -q -r requirements.txt
echo "✅ Backend dependencies installed"

mkdir -p uploads
echo "✅ Uploads directory created"

cd ..
echo ""

# Summary
echo "=================================================="
echo "✅ Setup Complete!"
echo "=================================================="
echo ""
echo "To start the application:"
echo ""
echo "Terminal 1 - Backend:"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  python app.py"
echo ""
echo "Terminal 2 - Frontend:"
echo "  cd frontend"
echo "  npm run dev"
echo ""
echo "Then open http://localhost:3000 in your browser"
echo ""
echo "📚 Documentation:"
echo "  - README.md          (Project overview)"
echo "  - IMPLEMENTATION.md  (Detailed implementation guide)"
echo "  - frontend/README.md (Frontend details)"
echo "  - backend/README.md  (Backend API docs)"
echo ""
