#!/bin/bash
set -e

# Warn if model folder isn't present (we'll mount/clone it later)
if [ ! -d "./Wan2.1-T2V-1.3B" ]; then
  echo "WARNING: checkpoint folder ./Wan2.1-T2V-1.3B not found."
  echo "Either mount it as a volume or clone it inside the container."
fi

# Start FastAPI server
uvicorn app:app --host 0.0.0.0 --port 8000 --workers 1
