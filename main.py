from fastapi import FastAPI
from pydantic import BaseModel
from jobspy import scrape_jobs
import pandas as pd

app = FastAPI()


class SearchRequest(BaseModel):
    search_term: str
    location: str = "United States"
    results_wanted: int = 10
    site_name: list[str] = ["indeed", "linkedin", "zip_recruiter"]


@app.post("/search")
def search_jobs(req: SearchRequest):
    jobs = scrape_jobs(
        site_name=req.site_name,
        search_term=req.search_term,
        location=req.location,
        results_wanted=req.results_wanted,
        hours_old=24,
    )
    return jobs.where(pd.notna(jobs), None).to_dict(orient="records")


@app.get("/health")
def health():
    return {"status": "ok"}
