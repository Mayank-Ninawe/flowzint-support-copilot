#!/usr/bin/env bash
set -e

echo "=============================="
echo " FlowZint Support Co-pilot"
echo " DEMO MODE - For Judges"
echo "=============================="

# Step 1: Backend setup
echo "[1/5] Activating Python environment..."
cd "$(dirname "$0")/../backend"
source .venv/bin/activate

# Step 2: Fresh seed (reset + reseed demo data)
echo "[2/5] Resetting and reseeding demo data..."
rm -f support_copilot.db
rm -rf chroma_db
python -m app.seed
echo "      Demo data loaded successfully."

# Step 3: Start backend
echo "[3/5] Starting backend on http://localhost:8000 ..."
uvicorn app.main:app --port 8000 &
BACKEND_PID=$!
sleep 2

# Step 4: Health check
echo "[4/5] Running health check..."
HEALTH=$(curl -s http://localhost:8000/health || echo "FAILED")
if [[ "$HEALTH" == *"ok"* ]]; then
  echo "      Backend healthy."
else
  echo "      WARNING: Backend health check failed. Check logs."
fi

# Step 5: Start frontend
echo "[5/5] Starting frontend on http://localhost:5173 ..."
cd "$(dirname "$0")/../frontend"
npm run dev &
FRONTEND_PID=$!

echo ""
echo "=============================="
echo " DEMO READY"
echo " Open → http://localhost:5173"
echo " API  → http://localhost:8000/docs"
echo "=============================="
echo ""
echo " DEMO FLOW FOR JUDGES:"
echo " 1. Open http://localhost:5173"
echo " 2. Click any ticket from the list"
echo " 3. Click 'Generate Summary'"
echo " 4. Click 'Run Compliance Check'"
echo " 5. Click 'Suggest Reply'"
echo "=============================="

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo 'Demo stopped.'" EXIT
wait