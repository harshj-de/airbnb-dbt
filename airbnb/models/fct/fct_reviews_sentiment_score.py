from textblob import TextBlob

def get_sentiment(text):
    if text is None:
        return None
    return TextBlob(text).sentiment.polarity

def model(dbt, session):
    dbt.config(materialized="table", packages=["textblob", "pandas", "pyarrow"])

    review_df = dbt.ref("fct_reviews").to_pandas()

    review_df["SENTIMENT_SCORE"] = review_df["REVIEW_TEXT"].apply(get_sentiment)

    return review_df