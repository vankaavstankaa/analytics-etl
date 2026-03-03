from google.cloud import bigquery
from config.settings import get_bq_client

def run_daily_etl():
    client = get_bq_client()
    query = """
        SELECT date, user_id, event_type, revenue
        FROM `analytics-prod-12345.events.daily_summary`
        WHERE date = CURRENT_DATE() - 1
    """
    df = client.query(query).to_dataframe()
    print(f"Fetched {len(df)} rows for daily ETL")
    return df

if __name__ == "__main__":
    run_daily_etl()
