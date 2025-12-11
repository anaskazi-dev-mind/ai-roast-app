import os
import google.generativeai as genai
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from PIL import Image
from google.generativeai.types import HarmCategory, HarmBlockThreshold

# Load API key
load_dotenv()

# Configure Google Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400
    
    file = request.files['image']

    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    try:
        img = Image.open(file.stream)

        # Use the standard stable model
        model = genai.GenerativeModel('models/gemini-flash-latest')

        # SAVAGE ROAST PROMPT
        prompt = """
        You are a viral internet roaster. Look at this photo and destroy the user's vibe.
        
        RULES:
        1. NO hashtags (###), NO bolding (**). Just raw text.
        2. Keep it under 60 words. Short and punchy.
        3. Use Gen Z slang (mid, cringe, npc, cooked, rizz) naturally.
        4. Focus on the outfit, the pose, or the background.
        5. Be absolutely ruthless but funny.
        
        Output: Plain text only.
        """

        # Safety Settings (Allowing High Roasting Levels)
        safety_settings = {
            HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
            HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_ONLY_HIGH,
            HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
            HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
        }

        response = model.generate_content([prompt, img], safety_settings=safety_settings)
        
        if response.text:
            # Clean up any Markdown formatting if the AI forgets
            clean_text = response.text.replace('#', '').replace('*', '')
            return jsonify({'result': clean_text})
        else:
            return jsonify({'result': "The AI is speechless. You broke the roast machine."})

    except ValueError:
        return jsonify({'result': "Safety Filter Triggered. Try a different photo."})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=3000)