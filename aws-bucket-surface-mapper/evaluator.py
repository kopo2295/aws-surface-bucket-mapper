def evaluate_bucket_risk(name, acl, policy_status, encryption):
    """
    Evaluate the security risk of an s3 bucket based on ACL, policy, and encryption.

    Return a list of issues found.
    """
    issues = []

    acl = acl or {}
    policy_status = policy_status or {}
    encryption = encryption or {}


    #check ACL for public read/write access
    for grant in acl.get('Grants', []):
        grantee = grant.get('Grantee', {})
        if grantee.get('Type') == 'Group' and 'AllUsers' in grantee.get('URI', ''):
            permission = grant.get('Permission')
            issues.append(f"Public {permission} via ACL")

    # check policy for public access
    if policy_status.get('PolicyStatus', {}).get('IsPublic', False):
        issues.append("Bucket policy allows public access")

    #check encryption status
    sse_config = encryption.get('ServerSideEncryptionConfiguration', {})
    rules = sse_config.get('Rules', [])
    if not rules:
        issues.append("No server-side encryption")

    return issues
