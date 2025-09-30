import boto3
import os

def lambda_handler(event, context):
    s3 = boto3.client('s3')
    
    bucket_name = 'mybucket-nik-v'
    object_key = 'C:\Users\pc\Downloads\Untitled design.png'
    file_content = b'This is just some example content or a file you read in'

    s3.put_object(Bucket=mybucket-nik-v, Key=object_key, Body=file_content)
    
    return {
        'statusCode': 200,
        'body': 'Upload successful!'
    }
