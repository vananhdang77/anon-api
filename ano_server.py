# anon_server.py
from fastapi import FastAPI
from pydantic import BaseModel

from ano_model import anonymise_text

app = FastAPI()


class TextIn(BaseModel):
    text: str


class TextOut(BaseModel):
    anonymised: str


@app.post("/anonymics", response_model=TextOut)
def anonymise_endpoint(payload: TextIn):
    return TextOut(anonymised=anonymise_text(payload.text))
