# boto3 library is which is used to do aws task by using python
import boto3

s3 = boto3.resource("s3")
def show_bucket(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)




def create_bucket(s3):
    s3.create_bucket(
        Bucket = "myawsbucket-junun-bactch-2"
        ,CreateBucketConfiguration={
            "LocationConstraint":"ap-south-1"
        }
    )
# create_bucket(s3)
# show_bucket(s3)


def upload_bucket(s3, file_name, bucket_name, key_name):
    with open(file_name, "rb") as data:
        s3.Bucket(bucket_name).put_object(Key=key_name, Body=data)

file_name=r"D:\Python for devops\backups\backup_2025-39-02_18-39-49.tar.gz"
bucket_name="myawsbucket-junun-bactch-2"
key_name="my_backup.tar.gz"
upload_bucket(s3,file_name,bucket_name,key_name)   
