from flask import Flask,render_template,request
from textblob import TextBlob

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():
    sentiment = None
    polarity = None
    subjectivity = None
    user_text = ""
    color = None

    if request.method == "POST":
        user_text = request.form["user_text"]
        if not user_text.strip():

            return render_template("index.html",error = "Please enter some text.")
        blob = TextBlob(user_text)

        polarity = round(blob.sentiment.polarity,2)
        subjectivity = round(blob.sentiment.subjectivity,2)

        if polarity > 0:
            sentiment = "Positive"
            color = "green"

        elif polarity < 0:
            sentiment = "Negative"
            color = "red"

        else:
            sentiment = "Neutral"
            color = "gray"

    return render_template("index.html",sentiment = sentiment, polarity = polarity,
     subjectivity = subjectivity, user_text = user_text, color = color)

if __name__ == "__main__":
    app.run(debug=True)