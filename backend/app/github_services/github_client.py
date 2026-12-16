import requests
from app.models.github import ChangedFile
from urllib.parse import urlparse

from app.models.github import PullRequest

def parse_pr_url(url: str) -> tuple[str, str, int]:
    parsed = urlparse(url.strip())
    parts = parsed.path.strip("/").split("/")

    if (
        parsed.scheme != "https"
        or parsed.netloc != "github.com"
        or len(parts) != 4
        or parts[2] != "pull"
        or not parts[3].isdigit()
        or int(parts[3]) <= 0
    ):
        raise ValueError("Invalid GitHub PR URL")

    owner = parts[0]
    repo = parts[1]
    pr_number = int(parts[3])

    return owner, repo, pr_number

def fetch_pr_files(
    pr_url: str
) -> list[ChangedFile]:

    owner, repo, pr_number = parse_pr_url(pr_url)

    api_url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/pulls/{pr_number}/files"
    )
    # Paginate through the results to get all files, as GitHub API returns a maximum of 100 files per page
    files: list[ChangedFile] = []
    params = {"per_page": 100}

    while api_url:
        response = requests.get(
            api_url,
            params=params,
            timeout=30
        )
        response.raise_for_status()

        for file in response.json():
            files.append(
                ChangedFile(
                    filename=file["filename"],
                    status=file["status"],
                    patch=file.get("patch") or "",
                    additions=file["additions"],
                    deletions=file["deletions"]
                )
            )

        # Get the URL of the next page, if available
        api_url = response.links.get("next", {}).get("url")

        # The next URL already contains query parameters
        params = None

    return files




def fetch_pr_metadata(owner: str, repo: str, pr_number: int) -> dict:
    api_url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/pulls/{pr_number}"
    )

    response = requests.get(api_url, timeout=30)
    response.raise_for_status()

    return response.json()



def fetch_pull_request(pr_url: str) -> PullRequest:
    owner, repo, pr_number = parse_pr_url(pr_url)

    metadata = fetch_pr_metadata(owner, repo, pr_number)
    files = fetch_pr_files(pr_url)

    return PullRequest(
        owner=owner,
        repo=repo,
        number=pr_number,
        title=metadata["title"],
        description=metadata.get("body") or "",
        base_branch=metadata["base"]["ref"],
        head_branch=metadata["head"]["ref"],
        base_sha=metadata["base"]["sha"],
        head_sha=metadata["head"]["sha"],
        head_repository=(
            metadata["head"].get("repo") or {}
        ).get("full_name"),
        files=files
    )