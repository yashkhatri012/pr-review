from app.github_services.github_client import fetch_pull_request
from app.github_services.pr_processor import prepare_pull_request

from app.review import review_file

pr_url = input("Enter PR URL: ")

pr = fetch_pull_request(pr_url)
prepared_pr = prepare_pull_request(pr)

if prepared_pr.files:
    result = review_file(
        prepared_pr,
        prepared_pr.files[0]
    )

    print(result.model_dump_json(indent=2))