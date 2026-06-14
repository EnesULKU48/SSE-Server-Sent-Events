import asyncio
import random
from datetime import datetime
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

async def event_generator():
    while True:
        price = round(random.uniform(100.0, 105.0), 2)
        time_now = datetime.now().strftime("%H:%M:%S")
        
        yield f"data: {{\"time\": \"{time_now}\", \"price\": {price}}}\n\n"
        
        await asyncio.sleep(1)

@app.get("/stream")
async def message_stream():
    return StreamingResponse(event_generator(), media_type="text/event-stream")