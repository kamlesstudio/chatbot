from fastapi import FastAPI, UploadFile, File
from src.workflow import build_workflow

app = FastAPI()
workflow = build_workflow()

@app.post("/analyze")
async def analyze(resume: UploadFile = File(...), jd: UploadFile = File(...)):
    resume_path = f"data/resumes/{resume.filename}"
    jd_path = f"data/job_descriptions/{jd.filename}"

    with open(resume_path, "wb") as f:
        f.write(await resume.read())

    with open(jd_path, "wb") as f:
        f.write(await jd.read())

    result = workflow.run((resume_path, jd_path))
    return {"analysis": result}
