# boto3 library is which is used to do aws task by using python
import boto3

s3 = boto3.resource("s3")
def show_bucket(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)

show_bucket(s3)
