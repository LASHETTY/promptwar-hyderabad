# Travel Planning & Experience Engine

This is an AI-powered travel planning application built for PromptWars Hyderabad hackathon.

## Features
- AI-generated travel itineraries
- Personalized recommendations
- Web-based interface

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and replace `your_api_key_here` with a valid Gemini API key from Google AI Studio.
3. Run the app: `python app.py`

## Usage
Open the web app at `http://127.0.0.1:5000/`, enter your travel details, and get AI-generated plans.

## API Key Notes
- Do not leave `GEMINI_API_KEY=your_api_key_here` in `.env`.
- If the key is invalid or expired, the app will show a clear error message.

## Cloud Run Deployment
1. Install Google Cloud SDK: https://cloud.google.com/sdk/docs/install
2. Authenticate and select your project:
   ```powershell
   gcloud auth login
   gcloud config set project YOUR_GCP_PROJECT_ID
   ```
3. Build and deploy to Cloud Run:
   ```powershell
   gcloud builds submit --tag gcr.io/YOUR_GCP_PROJECT_ID/promptwar-hyderabad
   gcloud run deploy promptwar-hyderabad \
     --image gcr.io/YOUR_GCP_PROJECT_ID/promptwar-hyderabad \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --set-env-vars GEMINI_API_KEY=
   ```
4. When deployment finishes, Cloud Run will give you the service URL.

> Keep `GEMINI_API_KEY` private in `.env` and use a real key for Cloud Run deployment.

## UI
This version includes a polished user interface with local SVG visuals and a smarter travel input form.