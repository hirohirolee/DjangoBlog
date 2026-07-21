#!/usr/bin/env bash
# =====================================================================
# Configuration Parameters for Database Download (Linux Bash)
# =====================================================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Google Drive File ID for db.sqlite3
FILE_ID="1l-p367Lp02-LpESoZuvOoT7uGO3-x20v"

# Local path where the database will be saved
DB_PATH="${SCRIPT_DIR}/db.sqlite3"

# Direct download link constructed from FILE_ID
DOWNLOAD_URL="https://drive.google.com/uc?export=download&id=${FILE_ID}"
