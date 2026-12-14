from app.github_services.github_client import fetch_pull_request
from app.github_services.pr_processor import prepare_pull_request

pr_url = input("Enter PR URL: ")

pr = fetch_pull_request(pr_url)
prepared_pr = prepare_pull_request(pr)

print(prepared_pr.model_dump_json(indent=2))