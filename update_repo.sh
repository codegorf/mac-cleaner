#!/bin/bash

# Quick update script for Mac Cleaner repository
# Usage: ./update_repo.sh "Your commit message here"

if [ -z "$1" ]; then
    echo "❌ Error: Please provide a commit message"
    echo "Usage: ./update_repo.sh \"Your commit message\""
    exit 1
fi

echo "📝 Staging all changes..."
git add .

echo "💾 Committing changes..."
git commit -m "$1"

echo "🚀 Pushing to GitHub..."
git push origin main

echo "✅ Done! Changes pushed to https://github.com/codegorf/mac-cleaner"
