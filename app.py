import os
from flask import Flask, request, render_template_string
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        destination = request.form['destination']
        dates = request.form['dates']
        interests = request.form['interests']
        prompt = f"Create a detailed travel itinerary for {destination} from {dates}. Interests: {interests}. Include daily plans, recommendations, and tips."
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        plan = response.text
        return render_template_string('''
        <h1>Travel Plan</h1>
        <pre>{{ plan }}</pre>
        <a href="/">Back</a>
        ''', plan=plan)
    return render_template_string('''
    <h1>Travel Planning Engine</h1>
    <form method="post">
        Destination: <input name="destination"><br>
        Dates: <input name="dates"><br>
        Interests: <input name="interests"><br>
        <input type="submit">
    </form>
    ''')

if __name__ == '__main__':
    app.run(debug=True)