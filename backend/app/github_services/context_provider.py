import os
import base64
import requests

from urllib.parse import quote

from app.models.github import PullRequest, ChangedFile


MAX_CONTENT_SIZE = 1000000


def get_file_content(
    pr: PullRequest,
    file: ChangedFile
) -> tuple[str | None, str]:

    if file.status == "removed":
        repository = f"{pr.owner}/{pr.repo}"
        ref = pr.base_sha
        version = "base"
    else:
        repository = pr.head_repository

        if not repository:
            return None, "Head repository unavailable"

        ref = pr.head_sha
        version = "head"

    path = quote(file.filename, safe="/")

    api_url = (
        f"https://api.github.com/repos/"
        f"{repository}/contents/{path}"
    )

    headers = {
        "Accept": "application/vnd.github+json"
    }

    token = os.getenv("GITHUB_TOKEN")

    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        response = requests.get(
            api_url,
            params={"ref": ref},
            headers=headers,
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        if not isinstance(data, dict):
            return None, "Not a regular file"

        if data.get("type") != "file":
            return None, "Not a regular file"

        if data.get("size", 0) > MAX_CONTENT_SIZE:
            return None, "File exceeds context size limit"

        if data.get("encoding") != "base64":
            return None, "Unsupported content encoding"

        content = base64.b64decode(
            data["content"]
        ).decode("utf-8")

        return content, f"Retrieved full {version} source"

    except requests.RequestException:
        return None, "GitHub content retrieval failed"

    except (ValueError, KeyError):
        return None, "Unable to decode file content"