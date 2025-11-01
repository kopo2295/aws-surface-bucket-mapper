import boto3
import botocore.exceptions
import requests

def send_alerts(subject: str, body: str, from_email: str, to_email: str):
    ses = boto3.client("ses")
    try:
        response = ses.send_email(
            Source=from_email,
            Destination={"ToAddresses": [to_email]},
            Message={
                "Subject": {"Data": subject},
                "Body": {"Text": {"Data": body}}
            }

        )
        print("[+] Alert sent via email.")
        return response
    except botocore.exceptions.ClientError as e:
        print(f"[!] SES email failed: {e.response['Error']['Message']}")
        return None


def send_slack_alerts(webhook_url, message):
    try:
        resp = requests.post(webhook_url, json={"text": message})
        resp.raise_for_status()
        print("[+] Slack alert sent.")
        return resp
    except requests.exceptions.RequestException as e:
        print(f"[!] Slack alert failed: {e}")
        return None
