def get_jobs(mock=False):
    if mock:
        return [
            {"id": "1", "title": "Software Engineer", "location": "Remote", "status": "OPEN", "external_url": "https://example.com/job/1"}
        ]

def create_candidate(data, mock=False):
    return {"id": "101", "name": data["name"], "email": data["email"]}

def attach_candidate_to_job(candidate_id, job_id, mock=False):
    return {"status": "attached"}

def get_applications(job_id, mock=False):
    return [
        {"id": "500", "candidate_name": "John Doe", "email": "john@example.com", "status": "APPLIED"}
    ]