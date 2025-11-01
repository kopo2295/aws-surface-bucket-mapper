import boto3
import botocore.exceptions
from evaluator import evaluate_bucket_risk

class BucketScanner:
    def __init__(self):
        self.s3 = boto3.client('s3')

    def list_buckets(self):
        """List all S3 buckets in the AWS account."""
        try:
            response = self.s3.list_buckets()
            return response.get('Buckets', [])
        except botocore.exceptions.ClientError as e:
            print(f"[!] Could not list buckets: {e}")
            return []

    def list_objects_if_public(self, bucket_name):
        #list objects only if bucket is public
        try:
            objects_resp = self.s3.list_objects_v2(Bucket=bucket_name)
            objects =[obj['Key'] for obj in objects_resp.get('Contents', [])] if 'Contents' in objects_resp else []
            return objects
        except botocore.exceptions.ClientError as e:
            print(f"[!] Could not list objects in {bucket_name}: {e}")
            return []

    def run(self):
        # main scan routine
        findings = []
        buckets = self.list_buckets()

        for bucket in buckets:
            bucket_name = bucket['Name']
            print(f"[+] checking {bucket_name}")

            try:
                #get ACL
                try:
                    acl = self.s3.get_bucket_acl(Bucket=bucket_name)
                except botocore.exceptions.ClientError:
                    acl = None

                # get policy
                try:
                    policy = self.s3.get_bucket_policy_status(Bucket=bucket_name)
                except botocore.exceptions.ClientError:
                    policy = None

                # get encryption
                try:
                    encryption = self.s3.get_bucket_encryption(Bucket=bucket_name)
                except botocore.exceptions.ClientError:
                    encryption = None

                #  evaluate risk
                issues = evaluate_bucket_risk(bucket_name, acl, policy, encryption)


                #check versioning
                try:
                    versioning = self.s3.get_bucket_versioning(Bucket=bucket_name)
                    if versioning.get("Status") != "Enabled":
                        issues.append("Versioning not enabled")
                except Exception:
                    issues.append("Versioning check failed")

                #check logging
                try:
                    logging_conf = self.s3.get_bucket_logging(Bucket=bucket_name)
                    if not logging_conf.get("LoggingEnabled"):
                        issues.append("Access logging not enabled")
                except Exception:
                    issues.append("Logging check failed")

                #if issues found, add  findings
                if issues:
                    finding = {
                        "bucket": bucket_name,
                        "issues": issues
                    }

                    #try listing public objects
                    objects = self.list_objects_if_public(bucket_name)
                    if objects:
                        finding["exposed_objects"] = objects

                    findings.append(finding)


            except botocore.exceptions.ClientError as e:
                print(f"[!] skipping {bucket_name}: {str(e)}")

        return findings

if __name__ == "__main__":
    scanner = BucketScanner()
    results = scanner.run()
    for result in results:
        print(result)
