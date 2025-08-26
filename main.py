# main.py (Corrected Version)

import os
from flask import Flask, request, jsonify, render_template
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# --- Groq API Call Function (Now Synchronous) ---
def ask_groq(prompt: str, api_key: str) -> str:
    """
    Sends a prompt to the Groq API and returns the model's response.
    """
    try:
        client = Groq(api_key=api_key)
        # REMOVED 'await' from the next line
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a research assistant that writes detailed, well-structured, and academic-style reports. Format your response in Markdown."
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama3-70b-8192", # Or use "mixtral-8x7b-32768"
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"An error occurred: {e}")
        return f"Groq API error: {str(e)}"

# --- Research Generation Pipeline (Now Synchronous) ---
def generate_report(topic: str, api_key: str) -> str:
    """
    Generates a detailed research report on a given topic using a two-step process.
    """
    # 1. Initial Draft Generation
    base_prompt = f"""Generate a detailed research report on the topic: "{topic}".
    
    The report should include:
    - An Introduction
    - Background and context
    - Current state of research or technology
    - Key findings or insights
    - Case studies or examples
    - Future directions or trends
    - References (even simulated ones are okay)
    
    Make it suitable for academic or professional readers.
    """
    
    print("Generating initial report...")
    # REMOVED 'await' from the next line
    initial_report = ask_groq(base_prompt, api_key)
    
    # 2. Enhancement and Refinement
    enhancement_prompt = f"""Here is an initial research report on "{topic}":

    {initial_report}
    
    ---
    Now, please enhance this report. Your task is to:
    - Enhance it by adding more technical details and specific examples.
    - Improve the clarity, depth, and flow of the content.
    - Simulate visuals where appropriate by describing charts or infographics (e.g., "[CHART: A bar chart showing the growth of AI adoption from 2020-2025.]").
    - Suggest practical implications or applications of the research.
    - Maintain a formal, academic tone throughout.
    
    Return only the final, enhanced report, fully formatted in Markdown.
    """
    
    print("Enhancing the report...")
    # REMOVED 'await' from the next line
    enhanced_report = ask_groq(enhancement_prompt, api_key)
    
    return enhanced_report

# --- Flask Routes ---
@app.route('/')
def index():
    """Renders the main HTML page."""
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    """Handles the report generation request from the frontend."""
    try:
        data = request.get_json()
        topic = data.get('topic')
        api_key = os.getenv('GROQ_API_KEY')

        if not topic:
            return jsonify({"error": "Topic is required."}), 400
        if not api_key:
            return jsonify({"error": "GROQ_API_KEY is not set."}), 500

        # Run the synchronous function directly
        report = generate_report(topic, api_key)
        
        return jsonify({"report": report})

    except Exception as e:
        print(f"Server error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)