#!/usr/bin/env bash
set -e

echo "=============================="
echo " FlowZint Support Co-pilot"
echo " Dev Environment Starting..."
echo "=============================="

# Step 1: Backend virtual environment
echo "[1/5] Setting up Python virtual environment..."
cd "$(dirname "$0")/../backend"

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
  echo "      Virtual env created."
else
  echo "      Virtual env already exists, skipping."
fi

source .venv/bin/activate

# Step 2: Install Python dependencies
echo "[2/5] Installing Python dependencies..."
pip install -q -r requirements.txt

# Step 3: Seed database and vector store
echo "[3/5] Seeding database and vector store..."
python -m app.seed

# Step 4: Start backend in background
echo "[4/5] Starting FastAPI backend on http://localhost:8000 ..."
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!
echo "      Backend PID: $BACKEND_PID"

# Step 5: Start frontend
echo "[5/5] Starting React frontend on http://localhost:5173 ..."
cd "$(dirname "$0")/../frontend"
npm install --silent
npm run dev &
FRONTEND_PID=$!
echo "      Frontend PID: $FRONTEND_PID"

echo ""
echo "=============================="
echo " Backend  → http://localhost:8000"
echo " Frontend → http://localhost:5173"
echo " API Docs → http://localhost:8000/docs"
echo "=============================="
echo "Press Ctrl+C to stop all services."

# Wait and cleanup on exit
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo 'Services stopped.'" EXIT
wait