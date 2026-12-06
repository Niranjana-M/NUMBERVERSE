import os
from flask import Flask, render_template, request, session, redirect, url_for
import random
import string
from collections import Counter

app = Flask(__name__)
app.secret_key = os.environ.get(
    "SECRET_KEY",
    "numberverse-local-development-key"
)


@app.route("/")
def home():
    return render_template("index.html")


# Number Guessing Game
@app.route("/game", methods=["GET", "POST"])
def game():

    if "secret_number" not in session:
        session["secret_number"] = random.randint(1, 100)
        session["attempts"] = 0
        session["best_score"] = 0
        session["game_over"] = False

    message = "Guess a number between 1 and 100."
    score = None

    if request.method == "POST":

        action = request.form.get("action")

        # Restart the game
        if action == "restart":

            session["secret_number"] = random.randint(1, 100)
            session["attempts"] = 0
            session["game_over"] = False

            message = "New game started! Make your guess."

        elif session["game_over"]:

            message = "Game over! Click Play Again to start a new game."

        else:

            try:
                guess = int(request.form.get("guess", ""))

                if guess < 1 or guess > 100:
                    message = "Enter a number between 1 and 100."

                else:
                    session["attempts"] += 1

                    attempts = session["attempts"]
                    secret = session["secret_number"]

                    if guess == secret:

                        score = max(0, 100 - (attempts - 1) * 10)

                        if score > session["best_score"]:
                            session["best_score"] = score

                        message = f"Congratulations! Your score is {score}."
                        session["game_over"] = True

                    elif guess > secret:
                        message = "Too High! Try a smaller number."

                    else:
                        message = "Too Low! Try a bigger number."

                    if attempts == 7 and guess != secret:
                        message = f"Game Over! The correct number was {secret}."
                        session["game_over"] = True

            except (ValueError, TypeError):
                message = "Please enter a valid whole number."

    return render_template(
        "game.html",
        message=message,
        attempts=session["attempts"],
        best_score=session["best_score"],
        score=score,
        game_over=session["game_over"]
    )

# Word Counter
@app.route("/word-counter", methods=["GET", "POST"])
def word_counter():

    total_words = 0
    unique_words = 0
    top_words = []
    error = None

    if request.method == "POST":

        text = request.form.get("text", "")

        uploaded_file = request.files.get("file")

        # Read uploaded text file
        if uploaded_file and uploaded_file.filename:

            if not uploaded_file.filename.lower().endswith(".txt"):
                error = "Please upload a .txt file."

            else:
                try:
                    text = uploaded_file.read().decode("utf-8")
                except UnicodeDecodeError:
                    error = "Unable to read the file. Please use UTF-8 encoding."

        if not error:

            # Convert to lowercase
            text = text.lower()

            # Remove punctuation
            text = text.translate(
                str.maketrans("", "", string.punctuation)
            )

            # Split into words
            words = text.split()

            # Count word frequency
            word_counts = Counter(words)

            total_words = len(words)
            unique_words = len(word_counts)

            top_words = word_counts.most_common(10)

    return render_template(
        "word_counter.html",
        total_words=total_words,
        unique_words=unique_words,
        top_words=top_words,
        error=error
    )
if __name__ == "__main__":
    app.run(debug=True)