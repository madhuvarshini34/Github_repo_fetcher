from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

from database import create_table, insert_repositories

app = FastAPI()

# Run table creation once at startup
create_table()

class GitHubUser(BaseModel):
    username: str

@app.post("/insert_repos")
def insert_github_repositories(user: GitHubUser):
    github_api_url = f"https://api.github.com/users/{user.username}/repos"
    response = requests.get(github_api_url)

    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="GitHub user not found or API error.")

    repos_data = response.json()
    if not repos_data:
        raise HTTPException(status_code=404, detail="No repositories found for this user.")

    simplified_repos = [
        {
            "name": repo["name"],
            "created_at": repo["created_at"]
        }
        for repo in repos_data
    ]

    insert_repositories(user.username, simplified_repos)

    return {
        "message": f"Inserted {len(simplified_repos)} repositories for user {user.username}.",
        "repositories": simplified_repos
    }
    
# Run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)