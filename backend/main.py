from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv


load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

app = FastAPI()

@app.get("/health")
def health():
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            return {"Status":"Okay", "DB":"Connected"}
    except Exception as e:
        return {"status": "error", "db": str(e)}
    