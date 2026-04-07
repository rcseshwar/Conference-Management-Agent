#!/bin/bash
# Configuration
SERVICE_NAME="conference-agent-api"
REGION="us-central1"

# Step 1: Read Project ID from gcloud
PROJECT_ID=$(gcloud config get-value project)
echo "Deploying to Project: $PROJECT_ID"

# Step 2: Build and Push container via Cloud Build (preferred for simplicity)
echo "Building container with Google Cloud Build..."
gcloud builds submit --tag gcr.io/$PROJECT_ID/$SERVICE_NAME

# Step 3: Deploy to Cloud Run
echo "Deploying to Cloud Run..."
gcloud run deploy $SERVICE_NAME \
  --image gcr.io/$PROJECT_ID/$SERVICE_NAME \
  --region $REGION \
  --allow-unauthenticated \
  --set-env-vars GOOGLE_CLOUD_PROJECT=$PROJECT_ID

echo "Deployment complete! Visit the URL above to chat."
