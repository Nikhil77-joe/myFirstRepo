import boto3

def lambda_handler(event, context):
    s3 = boto3.client('s3')
    
    bucket_name = 'aeternum-test1'
    
    # Define source and destination keys (object names)
    source_key = 'Input/BeStill.jpg'    # This is where the image currently is
    destination_key = 'Output/BeStill.jpg'  # This is where we want to copy it

    # Create the source dict for copy_object
    copy_source = {
        'Bucket': bucket_name,
        'Key': source_key
    }

    try:
        # Perform the copy
        s3.copy_object(Bucket=bucket_name, CopySource=copy_source, Key=destination_key)
        return {
            'statusCode': 200,
            'body': f'Successfully copied {source_key} to {destination_key}'
        }
    except Exception as e:
        print(f"Error: {e}")
        return {
            'statusCode': 500,
            'body': 'Failed to copy object'
        }
