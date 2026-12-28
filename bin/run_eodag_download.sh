#!/bin/bash

# Get the directory where this bash script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# Define the path to main.py
PYTHON_SCRIPT="$SCRIPT_DIR/run_download_eodag.py"

# Set default collection (Aerosols)
COLLECTION=${3:-"S5P_L2_AER_AI"} 

# Start/end date as input args
START_DATE=$1
END_DATE=$2
# START_DATE="2026-01-01"
# END_DATE="2026-01-01"

cmd=(
  uv run python "$PYTHON_SCRIPT"
  -c "$COLLECTION"
  -s "$START_DATE"
  -e "$END_DATE"
  )
# Execute the Python script
echo "Executing: ${cmd[*]}"
"${cmd[@]}"
