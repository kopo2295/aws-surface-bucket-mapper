from mapper.scanner import BucketScanner
from mapper.reporter import ReportManager
from mapper.utils.emailer import send_alert

def main():
    print("[*] Starting AWS Bucket Surface Mapper")

    #Initialize the bucket scanner and run the scan
    scanner = BucketScanner()
    findings = scanner.run()

    #Initialize the report manager to handle saving reports
    reporter = ReportManager()
    reporter.save(findings)
    reporter.save_csv(findings)


    #if any risky buckets are found, send an email alert
    if findings:
        summary = f"{len(findings)} risky buckets found."
        send_alert(
            subject="S3 Bucket Exposure Alert",   #email subject
            body=summary,                         #email body
            from_email="your_verified_email@example.com",
            to_email="recipient@example.com"
        )
    else:
        print("[+] No risky buckets found.")

if __name__ == "__main__":
    main()
