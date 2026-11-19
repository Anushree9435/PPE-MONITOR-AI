#!/bin/bash
# ==============================================================================
# PPE-CSPNet v2 Safety Compliance Monitoring System Launcher
# ==============================================================================

PROJECT_DIR="/Users/anushree/Downloads/PPE_Viewpoint_Compliance_System"

echo "================================================================="
echo "  STARTING PPE SAFETY COMPLIANCE MONITOR (PPE-CSPNet v2)         "
echo "================================================================="
echo "Directory: $PROJECT_DIR"
cd "$PROJECT_DIR" || exit 1

# Check if streamlit is already running on port 8501
if lsof -i :8501 > /dev/null 2>&1; then
    echo "System is already active on port 8501! Opening Google Chrome..."
    open -a "Google Chrome" http://localhost:8501
    exit 0
fi

echo "Launching Real-Time AI Safety Engine on Apple Silicon GPU (MPS)..."
# Automatically launch Google Chrome after 2 seconds
(sleep 2 && open -a "Google Chrome" http://localhost:8501) &

# Run Streamlit Application
python3 -m streamlit run demo/app.py --server.headless false
