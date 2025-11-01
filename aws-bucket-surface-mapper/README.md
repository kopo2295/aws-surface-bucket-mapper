# AWS Buckect surface Mapper
**AWS Buckect surface Mapper** is a python based security tool that can scan your AWS buckets for security miscofigurations-like publicly exposed buckets, missing encryption or logging-and provides actionable reports. It helps reduce your cloud attack with minimal effort

## features
-detects public s3 bucket exposure via ACL and bucket policies
-checks for missing server-side encryption, versioning, and access logging
-Generates JSON and optionally CSV reports
-Supports alert notification (email via Amazon SES, Slack intergration, )
-Easily integrates with dashboards and CI/CD pipelines

### prerequisites
-python 3.7 or higher
-AWS credentials configured via one of the following:
 - ~/.aws/credentials (default profile or named profile)
 -Environment variables (for EC2, Lambda, or other AWS services)

## Installation & setup
1.**clone the repo**
  ```bash
  git clone https://github.com/kopo2295/aws-bucket-surface-mapper.git
  cd aws-bucket-surface-mapper

  ```

  ### install dependecies
  ```bash
  pip install -r requirements.txt

  ```
