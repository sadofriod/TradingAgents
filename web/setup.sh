#!/bin/bash

echo "🚀 TradingAgents Web - Quick Start Script"
echo "=========================================="

# Check if we're in the web directory
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "❌ Please run this script from the web/ directory"
    exit 1
fi

# Backend setup
echo ""
echo "📦 Setting up backend..."
cd backend

if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
fi

echo "Installing backend dependencies..."
npm install

echo "Initializing database..."
npm run prisma:generate
npm run prisma:migrate

cd ..

# Frontend setup
echo ""
echo "📦 Setting up frontend..."
cd frontend

echo "Installing frontend dependencies..."
npm install

cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the application:"
echo "  1. Backend:  cd backend && npm run dev"
echo "  2. Frontend: cd frontend && npm run dev"
echo "  3. Visit:    http://localhost:3000"
echo ""
