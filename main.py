
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Job Feed API")


@app.get("/jobs")
def get_jobs(
    city: str = None,
    q: str = None
):
    jobs = load()

    return search(
        jobs,
        city=city,
        role_contains=q
    )
