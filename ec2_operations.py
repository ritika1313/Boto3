# --------------------------------- EC2 OPERATIONS ----------------------------------------------
import boto3;
# import exception handling class for AWS errors
from botocore.exceptions import ClientError

# Create EC2 client for Mumbai region (ap-south-1)
ec2 = boto3.client("ec2",region_name="ap-south-1")

# EC2 instance ID u want to control
instance_id = 'i-0535be9ed368d8ff8'

#-----------------------------------START INSTANCE -------------------------------------------
try:
    # Sending request to start EC2 instance
    response = ec2.start_instances(InstanceIds=[instance_id])
    # print AWS response
    print("Start response:",response)
    # Handle error like wrong instance ID / permission issues
except ClientError as e:
    print("Error starting instance:",e)


#-------------------------------------STOP INSTANCE----------------------------------------------------
try:
    # Sending request to stop EC2 instance
    response = ec2.stop_instances(InstanceIds=[instance_id])
    # print AWS response
    print("Stop response:",response)
    # Handle error
except ClientError as e:
    print("Error stop instance:",e)


#-----------------------------------------CREATE NEW INSTANCE---------------------------------------------------------------------------------

# Creating a new EC2 instance using Boto3
new_instances = ec2.create_instance(
    ImageId='ami-07a00cf47dbbc844c',     #AMI = OS id (eg. ubuntu)
    InstanceType='t3.micro',             #small instance type (free-tier eligible)
    KeyName='linux_for_devops',          #ssh key to connect to instance
    Mincount = 1,                        # minimum no. of instance to launch
    Maxcount = 1,                        # maximum no. of instance to launch
)