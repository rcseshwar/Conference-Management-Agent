# Conference Management Agent (MVP)

A multi-agent AI system built with **FastAPI**, **Vertex AI (Gemini 1.5 Flash)**, and **Cloud Firestore**. 

## Features
- **Primary Agent**: Orchestrates responses and invokes specialized tools.
- **Tools**:
  - `query_conference_info`: Retrieves schedule from Firestore.
  - `create_organizer_task`: Stores tasks in Firestore.
  - `schedule_calendar_event`: Adds events to the conference calendar index in Firestore.
- **Google Native**: Built for deployment on Google Cloud Run using only Google services.

## Prerequisites
1.  **Google Cloud Project**: You must have a GCP project and `gcloud` CLI installed.
2.  **API Enablement**:
    ```bash
    gcloud services enable aiplatform.googleapis.com firestore.googleapis.com run.googleapis.com cloudbuild.googleapis.com
    ```
3.  **Firestore**: Initialize Firestore in your project (using Native mode).

## Deployment
Simply run the deployment script:
```bash
./deploy.sh
```

## How to Test
1.  **Seed Data**: Once deployed, call the seed endpoint to populate the schedule:
    `POST <YOUR_URL>/dev/seed`
2.  **Chat**: Send a request to the `/chat` endpoint:
    ```bash
    curl -X POST <YOUR_URL>/chat \
         -H "Content-Type: application/json" \
         -d '{"message": "What is the keynote about and add a task to check the venue."}'
    ```

## Project Structure
- `app/agents/`: Gemini-powered orchestrator with tool-call logic.
- `app/tools/`: Shared logic for external services (Firestore).
- `app/db/`: Firestore client and CRUD operations.
- `Dockerfile`: Production-ready container image.
