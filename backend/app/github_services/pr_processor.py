
from pathlib import PurePosixPath


from app.models.github import (
    PullRequest,
    PreparedPullRequest,
    ReviewableFile,
    SkippedFile
)
from app.utils.ignore import IGNORED_EXTENSIONS,  IGNORED_FILES,  IGNORED_DIRECTORIES
MAX_PATCH_SIZE = 18000


def get_skip(file) -> bool | None:
    path = PurePosixPath(file.filename)

    if path.name in IGNORED_FILES:
        return True

    if path.suffix.lower() in IGNORED_EXTENSIONS:
        return True

    if any(part in IGNORED_DIRECTORIES for part in path.parts):
        return True

    if not file.patch or not file.patch.strip():
        return True

    if len(file.patch) > MAX_PATCH_SIZE:
        return True

    return False

def prepare_pull_request(pr: PullRequest) -> PreparedPullRequest:

    reviewable_files: list[ReviewableFile] = []
    skipped_files: list[SkippedFile] = []

    for file in pr.files:

        if get_skip(file):
            skipped_files.append(SkippedFile(filename=file.filename))
            continue

        reviewable_files.append(ReviewableFile(
            filename=file.filename,
            status=file.status,
            patch=file.patch,
            additions=file.additions,
            deletions=file.deletions
            )
        )

    return PreparedPullRequest(
        owner=pr.owner,
        repo=pr.repo,
        number=pr.number,
        title=pr.title,
        description=pr.description,
        files=reviewable_files,
        skipped_files=skipped_files
    )