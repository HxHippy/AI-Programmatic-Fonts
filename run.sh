#!/bin/bash
# Run Glyph Research Lab - FastAPI backend + Next.js UI

ROOT="$(cd "$(dirname "$0")" && pwd)"

echo "=========================================="
echo "  GLYPH RESEARCH LAB"
echo "  Kief Studio Research Project"
echo "=========================================="
echo ""

if [ "$1" = "dev" ]; then
    echo "Starting in development mode..."
    echo ""

    # Start FastAPI in background
    echo "[1/2] Starting FastAPI backend on port 8420..."
    source "$ROOT/.venv/bin/activate"
    python "$ROOT/src/api.py" &
    API_PID=$!
    sleep 2

    # Start UI
    echo "[2/2] Starting Next.js UI on port 3420..."
    cd "$ROOT/ui" && npm run dev &
    UI_PID=$!

    echo ""
    echo "=========================================="
    echo "  Services running:"
    echo "    API:  http://localhost:8420"
    echo "    Docs: http://localhost:8420/docs"
    echo "    UI:   http://localhost:3420"
    echo ""
    echo "  Press Ctrl+C to stop all services"
    echo "=========================================="

    # Wait and cleanup
    trap "kill $API_PID $UI_PID 2>/dev/null; exit" INT TERM
    wait

elif [ "$1" = "api" ]; then
    echo "Starting API only..."
    source "$ROOT/.venv/bin/activate"
    python "$ROOT/src/api.py"

elif [ "$1" = "ui" ]; then
    echo "Starting UI only..."
    cd "$ROOT/ui" && npm run dev

else
    echo "Usage:"
    echo "  ./run.sh dev   - Start both API and UI"
    echo "  ./run.sh api   - Start API only (port 8420)"
    echo "  ./run.sh ui    - Start UI only (port 3420)"
    echo ""
    echo "Or run separately:"
    echo ""
    echo "  Terminal 1 (API):"
    echo "    source .venv/bin/activate"
    echo "    python src/api.py"
    echo ""
    echo "  Terminal 2 (UI):"
    echo "    cd ui && npm run dev"
    echo ""
    echo "Then open: http://localhost:3420"
    echo "API docs:  http://localhost:8420/docs"
fi
