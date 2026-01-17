import os
import requests
import hmac
import hashlib
import json
from urllib.parse import unquote
from functools import wraps
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
# In a production app, you should restrict the origin to your actual frontend URL
CORS(app, resources={r"/generate": {"origins": "*"}})

# --- Authentication ---
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

def validate_tma_data(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('tma '):
            return jsonify({"error": "Authorization header missing or invalid"}), 401
        
        tma_data = auth_header.split(' ', 1)[1]

        if not TELEGRAM_BOT_TOKEN:
            # In a real app, you'd log this error server-side.
            return jsonify({"error": "Bot token not configured"}), 500
        
        try:
            parsed_data = dict(sorted([chunk.split('=', 1) for chunk in unquote(tma_data).split('&')]))
            received_hash = parsed_data.pop('hash')
            data_check_string = '\n'.join([f"{key}={value}" for key, value in parsed_data.items()])

            secret_key = hmac.new(key=b"WebAppData", msg=TELEGRAM_BOT_TOKEN.encode(), digestmod=hashlib.sha256).digest()
            calculated_hash = hmac.new(key=secret_key, msg=data_check_string.encode(), digestmod=hashlib.sha256).hexdigest()

            if calculated_hash != received_hash:
                return jsonify({"error": "Invalid TMA data: hash mismatch"}), 401

        except Exception as e:
            return jsonify({"error": f"Invalid TMA data: {str(e)}"}), 401
        
        return f(*args, **kwargs)
    return decorated_function
# --- End Authentication ---


DEEPSEEK_API_URL = "https://api.deepseek.com/chat/completions"

@app.route('/generate', methods=['GET'])
@validate_tma_data
def generate_text():
    if not DEEPSEEK_API_KEY:
        return jsonify({"error": "Deepseek API key not found"}), 500

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    }

    prompt = (
        "Generate a short, simple, and interesting fact in English (3-5 sentences). "
        "Then, provide a Russian translation of that fact. "
        "Return the result as a JSON object with two keys: 'english' and 'russian'. "
        "For example: {\"english\": \"The sky is blue.\", \"russian\": \"Небо голубое.\"}"
    )

    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant that provides interesting facts in English and their Russian translations in JSON format."},
            {"role": "user", "content": prompt}
        ],
        "response_format": {"type": "json_object"}
    }

    try:
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data)
        response.raise_for_status()
        
        llm_response_data = response.json()
        content_string = llm_response_data['choices'][0]['message']['content']
        content_json = json.loads(content_string)

        return jsonify(content_json)

    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Error calling Deepseek API: {e}"}), 500
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        return jsonify({"error": f"Error parsing LLM response: {e}"}), 500

if __name__ == '__main__':
    app.run(port=5001, debug=True)
