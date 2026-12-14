#!/usr/bin/env bash
set -e

echo "Installing/verifying Python 3 ML dependencies for Ubuntu..."

if python3 -c "import numpy, pandas, matplotlib, seaborn, sklearn" 2>/dev/null; then
    echo "All ML packages (numpy, pandas, matplotlib, seaborn, scikit-learn) are already installed!"
    exit 0
fi

# Prefer a clean virtual environment to avoid Ubuntu PEP 668 externally-managed-environment errors
if [ ! -d ".venv" ]; then
    python3 -m venv .venv || {
        echo "python3-venv not found; trying apt or --user install..."
        sudo apt-get update && sudo apt-get install -y python3-numpy python3-pandas python3-matplotlib python3-seaborn python3-sklearn || \
        python3 -m pip install --user --break-system-packages numpy pandas matplotlib seaborn scikit-learn
        exit 0
    }
fi

. .venv/bin/activate
pip install --upgrade pip
pip install numpy pandas matplotlib seaborn scikit-learn
echo "Done! Activate anytime with: source .venv/bin/activate"
