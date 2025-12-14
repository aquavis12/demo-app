#!/usr/bin/env python3
"""
Basic AWS operations using boto2 (legacy AWS SDK)
Compatible with Python 3.8 runtime
"""

import boto
from boto.s3.connection import S3Connection
from boto.ec2.connection import EC2Connection
import sys
import os

def connect_to_s3():
    """Connect to S3 using boto2"""
    try:
        # Using environment variables for credentials
        conn = S3Connection(
            aws_access_key_id=os.environ.get('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.environ.get('AWS_SECRET_ACCESS_KEY')
        )
        print("Successfully connected to S3")
        return conn
    except Exception as e:
        print(f"Error connecting to S3: {e}")
        return None

def list_s3_buckets(conn):
    """List all S3 buckets"""
    try:
        buckets = conn.get_all_buckets()
        print("\nS3 Buckets:")
        for bucket in buckets:
            print(f"  - {bucket.name}")
        return buckets
    except Exception as e:
        print(f"Error listing buckets: {e}")
        return []

def connect_to_ec2(region='us-east-1'):
    """Connect to EC2 using boto2"""
    try:
        conn = EC2Connection(
            aws_access_key_id=os.environ.get('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.environ.get('AWS_SECRET_ACCESS_KEY'),
            region=boto.ec2.get_region(region)
        )
        print(f"Successfully connected to EC2 in {region}")
        return conn
    except Exception as e:
        print(f"Error connecting to EC2: {e}")
        return None

def list_ec2_instances(conn):
    """List all EC2 instances"""
    try:
        reservations = conn.get_all_reservations()
        print("\nEC2 Instances:")
        for reservation in reservations:
            for instance in reservation.instances:
                print(f"  - {instance.id} ({instance.state})")
        return reservations
    except Exception as e:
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