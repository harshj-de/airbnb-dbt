{{
    config(
        materialized = 'view'
    )
}}
{{ config(event_time='created_at') }}

WITH src_listings AS (
    SELECT * FROM {{ ref('src_listings') }}
)
SELECT
    listing_id,
    listing_name,
    room_type,
    CASE 
        WHEN minimum_nights = 0 THEN 1
        ELSE minimum_nights
    END AS minimum_nights,
    host_id,
    NULLIF(REPLACE(price_str, '$')::NUMBER(10,2), 0) AS price,
    created_at,
    updated_at
FROM src_listings