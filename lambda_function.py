import boto3

codepipeline = boto3.client("codepipeline")

def lambda_handler(event, context):

    response = codepipeline.start_pipeline_execution(
        name="capstone-proj-15"
    )

    return {
        "statusCode": 200,
        "message": "Pipeline Triggered Successfully",
        "executionId": response["pipelineExecutionId"]
    }