import boto3

# Configure Boto3 client pointing to LocalStack Edge Endpoint
s3_client = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="mock_key",
    aws_secret_access_key="mock_secret",
    region_name="us-east-1"
)

def run_test():
    print("Checking LocalStack S3 Connection...")
    try:
        response = s3_client.list_buckets()
        print("Active Local Buckets:")
        buckets = response.get('Buckets', [])
        for bucket in buckets:
            print(f" - {bucket['Name']}")

        if buckets:
            target_bucket = buckets[0]['Name']
            sample_data = "id,name,value\n1,Alice,100\n2,Bob,250"
            s3_client.put_object(
                Bucket=target_bucket,
                Key="raw/sample.csv",
                Body=sample_data
            )
            print(f"Successfully uploaded raw data 'raw/sample.csv' to bucket '{target_bucket}'!")
        else:
            print("No buckets found. Make sure CDK deploy finished successfully.")
            
    except Exception as e:
        print(f"Error connecting to local stack: {e}")

if __name__ == "__main__":
    run_test()
