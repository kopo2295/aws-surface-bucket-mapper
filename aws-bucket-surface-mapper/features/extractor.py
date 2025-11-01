import json
import pandas as pd

def extract_features_from_file(log_file='data/raw_logs/cloudtrail.json'):
    with open(log_file, 'r') as f:
      events = json.load(f)

    records = []

    for event in events:
      try:
          detail = json.loads(event.get('CloudTrailEvent', '{}'))
      except json.JSONDecodeError:
        detail = {}

      records.append({
          "eventTime": event.get('EventTime'),
          "eventName": event.get('EventName'),

          "userName": event.get('Username') or detail.get('userIdentity', {}).get('userName', 'Unknown'),

          "sourceIPAddress": event.get('SourceIPAddress') or detail.get('sourceIPAddress', 'Unknown'),

          "awsRegion": detail.get('awsRegion', 'Unknown'),

          "eventSource": event.get('EventSource', ''),

          "resourceNames": ','.join(
              r.get('ResourceName', '') for r in event.get('Resources', [])
          ),
        })

    df = pd.DataFrame(records)
    df['eventTime'] = pd.to_datetime(df['eventTime'], errors='coerce')
    return df
