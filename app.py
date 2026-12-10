import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Get API key from .env
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Store conversation history
chat_history = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        user_message = data.get("message", "").strip()
        custom_instruction = data.get(
            "instruction",
            "You are a helpful AI assistant."
        ).strip()

        if not user_message:
            return jsonify({
                "error": "Please enter a message."
            }), 400

        # Add user message to history
        chat_history.append({
            "role": "user",
            "content": user_message
        })

        # Build conversation prompt
        conversation = custom_instruction + "\n\n"

        for message in chat_history:
            conversation += (
                message["role"].capitalize()
                + ": "
                + message["content"]
                + "\n"
            )

        conversation += "Assistant:"

        # Send request to Gemini
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=conversation
        )

        ai_response = response.text

        # Add AI response to history
        chat_history.append({
            "role": "assistant",
            "content": ai_response
        })

        return jsonify({
            "response": ai_response,
            "history": chat_history
        })

    except Exception as e:
        import traceback
        traceback.print_exc() 
        return jsonify({
            "error": "Something went wrong while contacting the AI.",
            "details": str(e)
        }), 500


@app.route("/clear", methods=["POST"])
def clear_chat():
    chat_history.clear()

    return jsonify({
        "message": "Chat history cleared."
    })


if __name__ == "__main__":
    app.run(debug=True)