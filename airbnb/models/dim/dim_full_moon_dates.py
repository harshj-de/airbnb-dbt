import holidays

de_holidays = holidays.Germany()


def is_holiday(date_value):
    return date_value in de_holidays


def model(dbt, session):
    dbt.config(materialized="table", packages=["holidays", "pandas", "pyarrow"], enabled=False)

    full_moon_df = dbt.ref("seed_full_moon_dates").to_pandas()

    full_moon_df["IS_HOLIDAY"] = full_moon_df["FULL_MOON_DATE"].apply(is_holiday)

    return full_moon_df