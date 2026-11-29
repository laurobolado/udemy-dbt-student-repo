from textblob import TextBlob

def score_sentiment(sentiment):
    return TextBlob(sentiment).sentiment.polarity

def model(dbt, session):
    dbt.config(
            materialized = "table",
            packages = ["textblob", "snowflake-connector-python[pandas]"]
        )

    fct_review_df = dbt.ref("fct_reviews")
    df = fct_review_df.to_pandas()
    df["SENTIMENT_SCORE"] = df["REVIEW_SENTIMENT"].apply(score_sentiment)

    return df