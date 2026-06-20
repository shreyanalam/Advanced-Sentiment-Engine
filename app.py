from textblob import TextBlob


def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, polarity


def main():
    print("=== Advanced Sentiment Engine ===")

    text = input("Enter a sentence: ")

    sentiment, polarity = analyze_sentiment(text)

    print("\nResults")
    print("-------------------")
    print("Text:", text)
    print("Sentiment:", sentiment)
    print("Polarity Score:", round(polarity, 2))


if __name__ == "__main__":
    main()