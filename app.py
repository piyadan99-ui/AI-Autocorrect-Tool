from flask import Flask, render_template, request, jsonify
import difflib
import re

app = Flask(__name__)

# Common spelling mistakes
corrections = {
    "teh": "the",
    "recieve": "receive",
    "recieved": "received",
    "seperate": "separate",
    "definately": "definitely",
    "definetly": "definitely",
    "becuase": "because",
    "beacuse": "because",
    "accomodate": "accommodate",
    "occured": "occurred",
    "untill": "until",
    "wich": "which",
    "thier": "their",
    "wierd": "weird",
    "freind": "friend",
    "adress": "address",
    "enviroment": "environment",
    " goverment": "government",
    "langauge": "language",
    "programing": "programming",
    "grammer": "grammar",
    "sucess": "success",
    "excellant": "excellent",
    "tomorow": "tomorrow",
    "tommorow": "tomorrow",
    "yestarday": "yesterday",
    "becouse": "because",
    "dont": "don't",
    "cant": "can't",
    "wont": "won't",
    "isnt": "isn't",
    "doesnt": "doesn't",
    "didnt": "didn't",
    "im": "I'm",
    "ive": "I've",
    "ill": "I'll"
}

# Small English vocabulary for fuzzy matching
vocabulary = {
    "hello", "world", "this", "is", "a", "good", "example",
    "text", "tool", "computer", "science", "engineering",
    "student", "project", "python", "programming", "language",
    "artificial", "intelligence", "machine", "learning",
    "the", "and", "to", "of", "in", "for", "with", "you",
    "are", "your", "my", "we", "they", "have", "has", "can",
    "will", "from", "that", "which", "because", "friend",
    "college", "study", "learn", "technology", "software",
    "development", "application", "website", "accuracy"
}

def correct_text(text):
    words = re.findall(r"\b[\w']+\b", text)
    corrections_found = []

    for word in words:
        lower_word = word.lower()

        # Direct correction
        if lower_word in corrections:
            corrected = corrections[lower_word]

            if word[0].isupper():
                corrected = corrected.capitalize()

            corrections_found.append({
                "original": word,
                "corrected": corrected
            })

        # Fuzzy matching
        elif len(lower_word) > 3 and lower_word not in vocabulary:
            matches = difflib.get_close_matches(
                lower_word,
                vocabulary,
                n=1,
                cutoff=0.85
            )

            if matches:
                corrections_found.append({
                    "original": word,
                    "corrected": matches[0]
                })

    corrected_text = text

    for item in corrections_found:
        corrected_text = re.sub(
            r"\b" + re.escape(item["original"]) + r"\b",
            item["corrected"],
            corrected_text
        )

    return corrected_text, corrections_found


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/autocorrect", methods=["POST"])
def autocorrect():
    data = request.get_json()

    text = data.get("text", "")

    corrected_text, changes = correct_text(text)

    return jsonify({
        "original": text,
        "corrected": corrected_text,
        "changes": changes,
        "count": len(changes)
    })


if __name__ == "__main__":
    app.run(debug=True)