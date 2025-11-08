import os
from dotenv import load_dotenv

load_dotenv()

DONUT_MODEL_ID = os.getenv("DONUT_MODEL_ID", "your-donut-model-id-or-path")
LAYOUTLMV3_MODEL_ID = os.getenv("LAYOUTLMV3_MODEL_ID", "your-layoutlmv3-model-id-or-path")

LLM_API_BASE = os.getenv("LLM_API_BASE", "")
LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_MODEL_NAME = os.getenv("LLM_MODEL_NAME", "")

USE_LLM_REPAIR = bool(LLM_API_KEY and LLM_MODEL_NAME)


def log(msg: str):
    print(msg, flush=True)
