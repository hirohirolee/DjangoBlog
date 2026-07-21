#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================="
echo "Setting up Python Virtual Environment..."
echo "=========================================="

# Check if python3 is installed
if ! command -v python3 >/dev/null 2>&1; then
    echo "[ERROR] python3 is not installed or not in PATH."
    echo "Please install Python 3 and try again."
    exit 1
fi

# Create virtual environment
if [ ! -d "${SCRIPT_DIR}/.venv" ]; then
    echo "Creating virtual environment in .venv..."
    python3 -m venv "${SCRIPT_DIR}/.venv" || {
        echo "[ERROR] Failed to create virtual environment."
        exit 1
    }
    echo "Virtual environment created successfully."
else
    echo ".venv already exists. Skipping creation."
fi

# Upgrade pip
echo "Upgrading pip..."
"${SCRIPT_DIR}/.venv/bin/python" -m pip install --upgrade pip

# Install dependencies
if [ -f "${SCRIPT_DIR}/requirement.txt" ]; then
    echo "Installing dependencies from requirement.txt..."
    "${SCRIPT_DIR}/.venv/bin/pip" install -r "${SCRIPT_DIR}/requirement.txt" || {
        echo "[ERROR] Failed to install dependencies."
        exit 1
    }
else
    echo "[WARNING] requirement.txt not found. Skipping installation."
fi

echo "=========================================="
echo "Setup complete successfully!"
echo "=========================================="
