from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import List, Any
import re

app = FastAPI(title="BFHL API")

# === Your details ===
FULL_NAME = "suyash_joshi"         
DOB_DDMMYYYY = "15112002"
EMAIL = "suyash.joshisj01@gmail.com"
ROLL_NUMBER = "22BIT0062"
# ====================

USER_ID = f"{FULL_NAME}_{DOB_DDMMYYYY}"

class Payload(BaseModel):
    data: List[Any] = Field(..., description="Array of values (strings recommended)")

_int_re = re.compile(r"^[+-]?\d+$")
_letters_re = re.compile(r"[A-Za-z]")
_specials_re = re.compile(r"[^A-Za-z0-9]")

def is_int_string(s: str) -> bool:
    return bool(_int_re.fullmatch(s))

def extract_letters(s: str) -> List[str]:
    return _letters_re.findall(s) or []

def extract_specials(s: str) -> List[str]:
    return _specials_re.findall(s) or []

@app.get("/")
def root():
    return {"status": "ok", "docs": "/docs", "route": "/bfhl"}

@app.post("/bfhl")
async def bfhl(payload: Payload, request: Request):
    try:
        items = payload.data if isinstance(payload.data, list) else []

        odd_numbers: List[str] = []
        even_numbers: List[str] = []
        alphabets_upper: List[str] = []
        specials: List[str] = []
        letters_for_concat: List[str] = []
        total_sum = 0

        for raw in items:
            s = str(raw)
            letters_for_concat.extend(extract_letters(s))

            if is_int_string(s):
                n = int(s)
                total_sum += n
                (even_numbers if abs(n) % 2 == 0 else odd_numbers).append(s)
            elif s.isalpha():
                alphabets_upper.append(s.upper())
            else:
                specials.extend(extract_specials(s))

        letters_rev = list(reversed(letters_for_concat))
        concat_chars = [(ch.upper() if i % 2 == 0 else ch.lower()) for i, ch in enumerate(letters_rev)]
        concat_string = "".join(concat_chars)

        return JSONResponse(status_code=200, content={
            "is_success": True,
            "user_id": USER_ID,
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets_upper,
            "special_characters": specials,
            "sum": str(total_sum),
            "concat_string": concat_string
        })

    except Exception as e:
        return JSONResponse(status_code=200, content={
            "is_success": False,
            "user_id": USER_ID,
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "error": "Unexpected error",
            "details": str(e)
        })
