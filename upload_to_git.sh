#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Configuration
TARGET_DIR="/home/pi/py-iptv/M3U8"
REPO_URL="https://github.com/alexptbg/py-iptv.git"
BRANCH="main"
COMMIT_MSG="Upload files and folders: $(date '+%Y-%m-%d %H:%M:%S')"

# Navigate to the target folder
cd "$TARGET_DIR" || { echo "Error: Directory $TARGET_DIR not found."; exit 1; }

# Initialize git if it is not already a repository
if [ ! -d ".git" ]; then
    echo "Initializing new Git repository..."
    git init -b "$BRANCH"
    git remote add origin "$REPO_URL"
else
    # Ensure the remote URL is set/updated
    git remote set-url origin "$REPO_URL" 2>/dev/null || git remote add origin "$REPO_URL"
fi

# Stage all files and folders (including deletions and hidden files)
echo "Staging all files..."
git add -A

# Commit only if there are changes
if git diff-index --quiet HEAD -- 2>/dev/null; then
    echo "No changes to commit."
else
    echo "Committing changes..."
    git commit -m "$COMMIT_MSG"
fi

# Push to the remote repository
echo "Pushing to $BRANCH..."
git push -u origin "$BRANCH"

echo "Upload complete!"
