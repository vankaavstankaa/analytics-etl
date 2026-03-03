import pandas as pd

def aggregate_revenue(df):
    return df.groupby('event_type')['revenue'].agg(['sum', 'count', 'mean'])

def filter_active_users(df, min_events=5):
    active = df.groupby('user_id').size().reset_index(name='cnt')
    active = active[active['cnt'] >= min_events]
    return df[df['user_id'].isin(active['user_id'])]
