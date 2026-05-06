import boto3    #import boto3 lib (aws sdk for python)
s3_client = boto3.client("s3")      #creating an S3 client to interact with amazon S3 services

# call aws api to list all s3 buckets in my system
response = s3_client.list_buckets()
for bucket in response['Buckets']:
    print(bucket['Name'])    #print all the buckets in my system

# ---------------------------------File uploading --------------------------------------
s3_client.upload_file('output.txt','first-myproject-123','remote-file.txt')     # here output.txt is a local file and 'first-myproject-123' is bucket name and 'remote-file.txt' is the file in S3
