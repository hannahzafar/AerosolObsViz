#!/bin/bash

# Get the directory where this bash script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

PYTHON_SCRIPT="$SCRIPT_DIR/run_download_earthaccess.py"

PRODUCT="PACE_OCI_L2_AER_UAA"

# Start/end date as input args
START_DATE=$1
END_DATE=$2
# START_DATE="2024-01-01"
# END_DATE="2024-12-31"

cmd=(
  uv run python "$PYTHON_SCRIPT"
  -p "$PRODUCT"
  -s "$START_DATE"
  -e "$END_DATE"
  )
# Execute the Python script
echo ""
echo "Executing: ${cmd[*]}"
"${cmd[@]}"
