"""List S3 buckets whose bucket-level Block Public Access is not fully on.

A flagged bucket is not necessarily public: review it. Read-only.
"""
import boto3
from botocore.exceptions import ClientError


def main():
    s3 = boto3.client("s3")
    for bucket in s3.list_buckets()["Buckets"]:
        name = bucket["Name"]
        try:
            config = s3.get_public_access_block(Bucket=name)
            safe = all(config["PublicAccessBlockConfiguration"].values())
        except ClientError as error:
            code = error.response["Error"]["Code"]
            if code != "NoSuchPublicAccessBlockConfiguration":
                print(f"ERROR  {name}: {code}")
                continue
            safe = False
        print(f"{'OK    ' if safe else 'REVIEW'} {name}")


if __name__ == "__main__":
    main()
