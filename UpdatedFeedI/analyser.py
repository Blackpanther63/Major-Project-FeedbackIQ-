from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

# Download once (will skip if already downloaded)
nltk.download('vader_lexicon')

# Initialize analyzer
sia = SentimentIntensityAnalyzer()

# Keyword list (you can modify later)
KEYWORDS = ["good", "bad", "damaged", "well packed"]


def analyze_reviews(reviews):
    result = {
        "positive": 0,
        "negative": 0,
        "neutral": 0,
        "keywords": {key: 0 for key in KEYWORDS}
    }

    for review in reviews:
        review_lower = review.lower()

        # --- Sentiment Analysis (VADER) ---
        score = sia.polarity_scores(review)

        if score['compound'] > 0.05:
            result["positive"] += 1
        elif score['compound'] < -0.05:
            result["negative"] += 1
        else:
            result["neutral"] += 1

        # --- Keyword Extraction ---
        for key in KEYWORDS:
            if key in review_lower:
                result["keywords"][key] += 1

    return result


# Test (temporary)
if __name__ == "__main__":
    reviews = [
        "Very good product",
        "Bad quality",
        "Well packed and delivered",
        "Totally damaged item",
        "Average experience",
        "Product was good but box was damaged"
    ]

    output = analyze_reviews(reviews)
    print(output)