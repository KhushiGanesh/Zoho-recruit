import json
import os
from ats_client import (
    get_jobs,
    create_candidate,
    attach_candidate_to_job,
    get_applications
)

MOCK_MODE = os.getenv("MOCK_MODE", "true").lower() == "true"

def list_jobs(event, context):
    jobs = get_jobs(mock=MOCK_MODE)
    return {"statusCode": 200, "body": json.dumps(jobs)}

def create_candidate_handler(event, context):
    body = json.loads(event["body"])
    candidate = create_candidate(body, mock=MOCK_MODE)
    attach_candidate_to_job(candidate["id"], body["job_id"], mock=MOCK_MODE)
    return {"statusCode": 201, "body": json.dumps({"message": "Candidate created"})}

def list_applications(event, context):
    job_id = event["queryStringParameters"]["job_id"]
    apps = get_applications(job_id, mock=MOCK_MODE)
    return {"statusCode": 200, "body": json.dumps(apps)}