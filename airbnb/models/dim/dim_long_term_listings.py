from snowflake.snowpark.functions import col

def model(dbt, session):
    dbt.config(materialized = "table")

    listings = dbt.ref("dim_listings_cleansed")

    long_term = (
        listings
        .filter(col("minimum_nights") >= 30)
        .select("listing_id", "listing_name", "price")
    )

    return long_term