from flask import Flask, render_template, request
from analyser import analyze_reviews
from scraper import get_reviews, get_product_link
import matplotlib.pyplot as plt
import os
import urllib.parse

app = Flask(__name__)

if not os.path.exists("static"):
    os.makedirs("static")


def generate_graphs(result):
    # sentiment graph
    labels = ['Positive', 'Negative', 'Neutral']
    values = [result['positive'], result['negative'], result['neutral']]

    plt.figure()
    plt.pie(values, labels=labels, autopct='%1.1f%%')
    plt.title("Sentiment Analysis")
    plt.savefig("static/sentiment.png")
    plt.close()

    # keyword graph
    keywords = result['keywords']
    if keywords:
        plt.figure()
        plt.bar(list(keywords.keys()), list(keywords.values()))
        plt.xticks(rotation=30)
        plt.title("Keyword Frequency")
        plt.tight_layout()
        plt.savefig("static/keywords.png")
        plt.close()


def calculate_rating(result):
    total = result['positive'] + result['negative'] + result['neutral']
    if total == 0:
        return 0

    score = (result['positive'] * 5 + result['neutral'] * 3 + result['negative'] * 1) / total
    return round(score, 1)


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        product_name = request.form.get("product")

        # 🔍 convert to search URL
        query = urllib.parse.quote(product_name)
        search_url = f"https://www.amazon.in/s?k={query}"

        # 🔗 get first product link
        product_url = get_product_link(search_url)

        # 📝 get reviews
        reviews = get_reviews(product_url)

        if not reviews:
            return render_template("index.html", result=None)

        result = analyze_reviews(reviews)

        generate_graphs(result)

        rating = calculate_rating(result)

        return render_template(
            "index.html",
            result=result,
            reviews=reviews[:10],
            rating=rating,
            product_name=product_name
        )

    return render_template("index.html", result=None)


if __name__ == "__main__":
    app.run(debug=True)