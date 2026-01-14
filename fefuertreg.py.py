from flask import Flask, request, jsonify
import google.generativeai as genai
import os

app = Flask(__name__)

# Configure Gemini API key
# genai.configure(api_key=os.environ["AIzaSyCx0bTCk7YlfhioQDe_xAn48TWrW3jYCSE"])
# Or directly:
genai.configure(api_key="AIzaSyCx0bTCk7YlfhioQDe_xAn48TWrW3jYCSE")

# Choose model
model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")

        if not user_message:
            return jsonify({"error": "No message provided"}), 400

        # Generate AI response
        response = model.generate_content(user_message)

        return jsonify({
            "user": user_message,
            "bot": response.text
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
