#!/usr/bin/env python3
"""
Basic AWS operations using boto2 (legacy AWS SDK)
Compatible with Python 3.8 runtime
"""

import boto3
import botocore.exceptions
import sys
import os

def connect_to_s3():
    """Connect to S3 using boto3"""
    try:
        # Using environment variables for credentials
        session = boto3.Session(
            aws_access_key_id=os.environ.get('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.environ.get('AWS_SECRET_ACCESS_KEY')
        )
        s3 = session.resource('s3')
        print("Successfully connected to S3")
        return s3
    except botocore.exceptions.ClientError as e:
        print(f"Error connecting to S3: {e}")
        return None

def list_s3_buckets(s3):
    """List all S3 buckets"""
    try:
        buckets = s3.buckets.all()
        print("\nS3 Buckets:")
        for bucket in buckets:
            print(f"  - {bucket.name}")
        return buckets
    except botocore.exceptions.ClientError as e:
        print(f"Error listing buckets: {e}")
        return []

def connect_to_ec2(region='us-east-1'):
    """Connect to EC2 using boto3"""
    try:
        session = boto3.Session(
            aws_access_key_id=os.environ.get('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.environ.get('AWS_SECRET_ACCESS_KEY'),
            region_name=region
        )
        ec2 = session.resource('ec2')
        print(f"Successfully connected to EC2 in {region}")
        return ec2
    except botocore.exceptions.ClientError as e:
        print(f"Error connecting to EC2: {e}")
        return None

def list_ec2_instances(ec2):
    """List all EC2 instances"""
    try:
        instances = ec2.instances.all()
        print("\nEC2 Instances:")
        for instance in instances:
            print(f"  - {instance.id} ({instance.state['Name']})")
        return list(instances)
    except botocore.exceptions.ClientError as e:
        print(f"Error listing instances: {e}")
        return []

def main():
    """Main function"""
    print("AWS boto2 Example - Python 3.8 Compatible")
    print("=" * 40)
    
    # Check for required environment variables
    if not os.environ.get('AWS_ACCESS_KEY_ID') or not os.environ.get('AWS_SECRET_ACCESS_KEY'):
        print("Warning: AWS credentials not found in environment variables")
        print("Set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY")
    
    # S3 Operations
    s3_conn = connect_to_s3()
    if s3_conn:
        list_s3_buckets(s3_conn)
    
    # EC2 Operations
    ec2_conn = connect_to_ec2()
    if ec2_conn:
        list_ec2_instances(ec2_conn)

if __name__ == "__main__":
    main()