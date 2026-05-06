# Boto3 => official Python SDK for amazon web services (AWS)
# it let u to interact with the AWS services like:
# 1. S3 (storage), EC2, DynamoDB, Lambda (serverless)

# ------------------------------------Boto3------------------------------------------
# for the installation of boto3 -> pip install boto3
# How does boto3 authenticate?
# Boto3 uses AWS credentials from IAM. 
# These credentials are configured using aws configure, which stores them in the local credentials file. 
# When boto3 client is created, it automatically picks credentials from the default credentials chain - like environment variables, config files, or IAM roles if running on EC2

# Boto3 is the official python SDK(software development kit) that allows developers to interact programmatically with AWS services like Amazon S3 and Amazon EC2.
