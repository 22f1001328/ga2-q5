from collections import defaultdict

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "ak_gc86qfcsmwhve9oxphaq017w"
EMAIL = "22f1001328@ds.study.iitm.ac.in"


@app.post("/analytics")
async def analytics(request: Request, x_api_key: str | None = Header(default=None)):
    if x_api_key != API_KEY:
        return JSONResponse(status_code=401, content={"detail": "Unauthorized"})

    body = await request.json()
    events = body.get("events", [])

    total_events = len(events)
    users = set()
    revenue = 0.0
    per_user_positive = defaultdict(float)

    for event in events:
        user = event.get("user")
        amount = event.get("amount", 0)

        if user is not None:
            users.add(user)

        if amount is not None and amount > 0:
            revenue += amount
            if user is not None:
                per_user_positive[user] += amount

    top_user = None
    if per_user_positive:
        top_user = max(per_user_positive.items(), key=lambda kv: kv[1])[0]

    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": len(users),
        "revenue": round(revenue, 2),
        "top_user": top_user,
    }