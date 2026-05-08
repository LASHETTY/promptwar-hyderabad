import os
from flask import Flask, request, render_template
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_KEY = os.getenv('GEMINI_API_KEY')
if GEMINI_KEY and GEMINI_KEY != 'your_api_key_here':
    genai.configure(api_key=GEMINI_KEY)
else:
    GEMINI_KEY = None

app = Flask(__name__)

def build_prompt(destination, dates, interests, travelers, budget, style):
    return (
        f"Create a detailed travel itinerary for {destination} from {dates}. "
        f"The plan is for {travelers} traveler(s). Interests: {interests}. "
        f"Travel style: {style}. Budget: {budget}. "
        "Include a daily schedule, top activities, dining suggestions, transportation tips, hotel recommendations, and a packing checklist. "
        "Make the response easy to read and suitable for a weekend or week-long trip."
    )

@app.route('/', methods=['GET', 'POST'])
def home():
    error = None
    if request.method == 'POST':
        destination = request.form.get('destination', '').strip()
        dates = request.form.get('dates', '').strip()
        interests = request.form.get('interests', 'Relaxation and culture').strip()
        travelers = request.form.get('travelers', '1').strip()
        budget = request.form.get('budget', 'Moderate').strip()
        style = request.form.get('style', 'Balanced').strip()

        if not destination or not dates:
            error = 'Please provide both destination and travel dates.'
            return render_template('index.html', error=error)

        if not GEMINI_KEY:
            error = 'Missing Gemini API key. Add GEMINI_API_KEY to .env and restart the app.'
            return render_template('index.html', error=error)

        try:
            prompt = build_prompt(destination, dates, interests, travelers, budget, style)
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(prompt)
            plan = response.text
            return render_template(
                'result.html',
                destination=destination,
                dates=dates,
                interests=interests,
                plan=plan,
            )
        except Exception as exc:
            error_text = str(exc)
            if 'API_KEY_INVALID' in error_text or 'not valid' in error_text.lower():
                error = (
                    'Your Gemini API key is invalid. Please update GEMINI_API_KEY in .env with a valid key from Google AI Studio and restart the app.'
                )
            else:
                error = f'Unable to generate your itinerary right now. {exc}'

    return render_template('index.html', error=error)

@app.route('/book', methods=['GET', 'POST'])
def book():
    booking_type = request.args.get('type', 'general')
    destination = request.args.get('destination', '')
    dates = request.args.get('dates', '')

    if request.method == 'POST':
        # Handle booking form submission
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        booking_details = request.form.get('details')

        # In a real app, you'd save this to a database or send to booking service
        # For now, just show a confirmation
        return render_template('booking_confirmation.html',
                             name=name,
                             booking_type=booking_type,
                             destination=destination,
                             dates=dates)

    return render_template('book.html',
                         booking_type=booking_type,
                         destination=destination,
                         dates=dates)
