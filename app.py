import aws_cdk as cdk
from aws_cdk import (
    Stack,
    aws_s3 as s3,
    aws_lambda as _lambda,
    aws_stepfunctions as sfn,
    aws_stepfunctions_tasks as tasks,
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

        # 3. Step Function Task
        lambda_task = tasks.LambdaInvoke(
            self, "ExecuteDataProcessing",
            lambda_function=processor_lambda,
            output_path="$.Payload"
        )

        # 4. Step Function State Machine Workflow
        sfn.StateMachine(
            self, "DataPipelineWorkflow",
            definition=lambda_task,
            state_machine_name="LocalDataPipeline"
        )

app = cdk.App()
ModernDataPipelineStack(app, "LocalDataPipelineStack")
app.synth()
