from flask import Flask, render_template, request

app = Flask(__name__)

faq_data = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! How can I help you?",
    "what are your opening hours":
        "Our opening hours are Monday to Friday, 9 AM to 6 PM.",
    "how can i contact support":
        "You can contact support at support@example.com.",
    "what is your return policy":
        "You can return a product within 30 days of purchase.",
    "where are you located":
        "We are located at 123 Main Street."
}


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    answer = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        answer = faq_data.get(
            question.lower(),
            "Sorry, I do not know the answer to that question."
        )

    return render_template(
        "index.html",
        question=question,
        answer=answer
    )


if __name__ == "__main__":
    app.run(debug=True)