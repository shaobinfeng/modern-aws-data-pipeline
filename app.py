import os
import aws_cdk as cdk
from aws_cdk import (
    Stack,
    aws_s3 as s3,
    aws_lambda as _lambda,
    RemovalPolicy
)
from constructs import Construct

class ModernDataPipelineStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # 1. S3 Data Lake Bucket
        raw_bucket = s3.Bucket(
            self, "RawDataLakeBucket",
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True
        )

        # 2. Processing Lambda Function
        processor_lambda = _lambda.Function(
            self, "DataProcessorHandler",
            runtime=_lambda.Runtime.PYTHON_3_10,
            handler="processor.handler",
            code=_lambda.Code.from_asset("src/lambda")
        )

app = cdk.App()

env = cdk.Environment(
    account=os.getenv("CDK_DEFAULT_ACCOUNT", "000000000000"),
    region=os.getenv("CDK_DEFAULT_REGION", "us-east-1")
)

ModernDataPipelineStack(app, "LocalDataPipelineStack", env=env)
app.synth()