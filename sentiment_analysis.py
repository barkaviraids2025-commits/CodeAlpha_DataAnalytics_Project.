from textblob import TextBlob
import pandas as pd

data = {
    "Review": [
        "This book is amazing and very interesting",
        "I did not like this book at all",
        "Average content, nothing special",
        "Very useful and well written",
        "Worst book I have ever read"
    ]
}

df = pd.DataFrame(data)

def get_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["Review"].apply(get_sentiment)

df.to_csv("sentiment_results.csv", index=False)

print("Sentiment Analysis Completed!")
print(df)
