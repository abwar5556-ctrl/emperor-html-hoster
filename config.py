import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "")

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")

GITHUB_USERNAME = os.getenv("GITHUB_USERNAME", "")

GITHUB_REPO = os.getenv(
    "GITHUB_REPO",
    "emperor-html-hoster"
)

BOT_NAME = "EMPEROR HTML HOSTER"

MAX_FILE_SIZE = 10 * 1024 * 1024
