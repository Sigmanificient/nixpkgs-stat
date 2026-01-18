import csv
import os
import requests
from datetime import datetime, timezone

REPO = "NixOS/nixpkgs"
API = f"https://api.github.com/repos/{REPO}"
CSV_PATH = "nixpkgs_stats.csv"

headers = {}
token = os.getenv("GITHUB_TOKEN")
if token:
    headers["Authorization"] = f"Bearer {token}"

repo_data = requests.get(API, headers=headers).json()
open_issues_total = repo_data["open_issues_count"]

prs = requests.get(
    f"{API}/pulls",
    headers=headers,
    params={"state": "open", "per_page": 1},
)

if "Link" in prs.headers:
    last_page = prs.headers["Link"].split("page=")[-1].split(">")[0]
    open_prs = int(last_page)
else:
    open_prs = len(prs.json())

open_issues_only = open_issues_total - open_prs
timestamp = datetime.now(timezone.utc).isoformat()

file_exists = os.path.isfile(CSV_PATH)

with open(CSV_PATH, "a", newline="") as f:
    writer = csv.writer(f)
    if not file_exists:
        writer.writerow(["timestamp", "open_prs", "open_issues"])
    writer.writerow([timestamp, open_prs, open_issues_only])

print("Stats collected:", timestamp, open_prs, open_issues_only)
