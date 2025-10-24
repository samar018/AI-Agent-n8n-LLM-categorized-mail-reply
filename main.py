from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/emails")
async def receive_emails(request: Request):
    raw_body = await request.body()
    print("RAW BODY:", raw_body)   # Debug print

    if not raw_body:
        return {"error": "Empty body received"}

    try:
        payload = await request.json()
    except Exception as e:
        return {"error": f"Invalid JSON: {str(e)}"}

    for mail_id in payload.get("projects", {}):
        print("Received mail ID:", mail_id)

    return {
        "status": "received",
        "count": len(payload.get("projects", {})),
        "data": payload
    }
