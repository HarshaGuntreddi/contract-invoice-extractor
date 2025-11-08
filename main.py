from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

from pipeline import extract_structured

app = FastAPI(title="contract-invoice-extractor", version="0.1.0")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    raw = await file.read()
    result = extract_structured(raw)
    return JSONResponse(result)
