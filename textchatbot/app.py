from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

responses = {
    "hi": ["Hello!", "Hey there!", "Hi! How can I help you today?"],
    "how are you": ["I'm just a bot, but I'm doing great!", "Feeling chatty today!"],
    "your name": ["I'm a simple chatbot.", "You can call me ChatBuddy!"],
    "bye": ["Goodbye!", "See you later!", "Take care!"]
}

def get_response(message):
    message = message.lower()
    for key in responses:
        if key in message:
            return random.choice(responses[key])
    return random.choice([
        "That's interesting!",
        "Tell me more!",
        "Hmm, I’m not sure I understand, could you rephrase?",
        "Let's talk about something else!"
    ])

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_message = request.json["message"]
    bot_reply = get_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
