#!/bin/bash

# TradingAgents Docker Compose Startup Script
# One-command deployment of the entire application stack

set -e

echo "╔══════════════════════════════════════════════════════════════════════════════╗"
echo "║              TradingAgents - Docker Compose Deployment                       ║"
echo "╚══════════════════════════════════════════════════════════════════════════════╝"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  No .env file found. Creating from .env.example..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "✅ Created .env file. Please edit it with your API keys."
        echo ""
        echo "Required API keys:"
        echo "  - OPENAI_API_KEY"
        echo "  - ALPHA_VANTAGE_API_KEY (optional)"
        echo ""
        read -p "Press Enter to continue after editing .env, or Ctrl+C to abort..."
    else
        echo "❌ .env.example not found. Please create .env manually."
        exit 1
    fi
fi

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker and try again."
    exit 1
fi

echo "🔍 Checking Docker Compose version..."
if ! docker-compose version > /dev/null 2>&1; then
    echo "❌ docker-compose not found. Please install Docker Compose."
    exit 1
fi

echo "✅ Docker and Docker Compose are ready"
echo ""

# Parse command line arguments
COMMAND=${1:-up}

case $COMMAND in
    up)
        echo "🚀 Starting all services..."
        echo ""
        docker-compose up -d
        echo ""
        echo "⏳ Waiting for services to be healthy..."
        sleep 10
        
        echo ""
        echo "📊 Service Status:"
        docker-compose ps
        
        echo ""
        echo "✅ All services started!"
        echo ""
        echo "╔═════════════════════════════════════════════════════════════════════════╗"
        echo "║                        Access Information                               ║"
        echo "╠═════════════════════════════════════════════════════════════════════════╣"
        echo "║  🌐 Web Interface:    http://localhost:3000                            ║"
        echo "║  🔧 Backend API:      http://localhost:3001/api                        ║"
        echo "║  📝 API Docs:         http://localhost:3001/api/analysis               ║"
        echo "╚═════════════════════════════════════════════════════════════════════════╝"
        echo ""
        echo "📝 View logs:"
        echo "   docker-compose logs -f                    # All services"
        echo "   docker-compose logs -f frontend           # Frontend only"
        echo "   docker-compose logs -f backend            # Backend only"
        echo ""
        echo "🛑 Stop services:"
        echo "   ./docker-start.sh down"
        echo ""
        ;;
        
    down)
        echo "🛑 Stopping all services..."
        docker-compose down
        echo "✅ All services stopped"
        ;;
        
    restart)
        echo "🔄 Restarting all services..."
        docker-compose restart
        echo "✅ All services restarted"
        ;;
        
    build)
        echo "🔨 Building all images..."
        docker-compose build --no-cache
        echo "✅ Build complete"
        ;;
        
    rebuild)
        echo "🔨 Rebuilding and restarting all services..."
        docker-compose down
        docker-compose build --no-cache
        docker-compose up -d
        echo "✅ Rebuild and restart complete"
        ;;
        
    logs)
        SERVICE=${2:-}
        if [ -z "$SERVICE" ]; then
            docker-compose logs -f
        else
            docker-compose logs -f $SERVICE
        fi
        ;;
        
    status)
        echo "📊 Service Status:"
        docker-compose ps
        echo ""
        echo "💾 Volume Usage:"
        docker volume ls | grep tradingagents
        echo ""
        echo "🌐 Network Info:"
        docker network ls | grep tradingagents
        ;;
        
    clean)
        echo "🧹 Cleaning up..."
        echo "⚠️  This will remove all containers, volumes, and networks."
        read -p "Are you sure? (y/N) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            docker-compose down -v
            docker system prune -f
            echo "✅ Cleanup complete"
        else
            echo "Cancelled"
        fi
        ;;
        
    *)
        echo "Usage: $0 {up|down|restart|build|rebuild|logs|status|clean}"
        echo ""
        echo "Commands:"
        echo "  up        - Start all services"
        echo "  down      - Stop all services"
        echo "  restart   - Restart all services"
        echo "  build     - Build all images"
        echo "  rebuild   - Rebuild and restart all services"
        echo "  logs      - View logs (optionally specify service)"
        echo "  status    - Show service status"
        echo "  clean     - Remove all containers, volumes, and networks"
        exit 1
        ;;
esac
