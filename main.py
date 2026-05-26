from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from jobspy import scrape_jobs
import pandas as pd
import traceback

app = FastAPI()


class SearchRequest(BaseModel):
    search_term: str
    location: str = "United States"
    results_wanted: int = 10
    site_name: list[str] = ["indeed", "zip_recruiter", "glassdoor"]


@app.post("/search")
def search_jobs(req: SearchRequest):
    try:
        jobs = scrape_jobs(
            site_name=req.site_name,
            search_term=req.search_term,
            location=req.location,
            results_wanted=req.results_wanted,
            hours_old=48,
        )
        if jobs is None or jobs.empty:
            return []
        return jobs.where(pd.notna(jobs), None).to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail={"error": str(e), "trace": traceback.format_exc()})


@app.get("/health")
def health():
    return {"status": "ok"}
