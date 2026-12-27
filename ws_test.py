import asyncio
import json
import websockets

WS_URL = "wss://melbet-ma.com/games-frame/sockets/notification-service?access_token=eyJhbGciOiJFUzI1NiIsImtpZCI6IjEiLCJ0eXAiOiJKV1QifQ.eyJzdWIiOiI1MC8xNzc5NTc5NzQzIiwicGlkIjoiOCIsImp0aSI6IjAvNGZiMzM2YzQyMTM5M2Y1NDkzZjJmM2RjN2NjOTNkNzNiNzA4YzRiMzMwMjNlODllNjA2Njc3ZTJkODZkZmFiYSIsImFwcCI6ImY1NzM0NzcyMTM0NjNmNzAzYTYxZjI5MzQ1ZDFhYjY0NWEzNGMyYTMiLCJzaWQiOiIwMWEyYjM2Ny0zNzkwLTcwYjQtYTk0YS1iMTgwMDI4OTBmNzUiLCJ4cGoiOiIxNzMxIiwieGdyIjoiMTczMSIsInNjb3BlIjoiYWxsIiwid3QiOiJ0cnVlIiwiYXhwaiI6MTcyOSwibmJmIjoxNzk4MzU2MzAwLCJleHAiOjE3OTgzNzA3MDAsImlhdCI6MTc5ODM1NjMwMH0.dQuYWAzW30kc-HSVa758B1igHSzWMvk1BAXxhhi1_E1rmPsCXqj4-k9uwgxnwrM9rgV0lqRqJU-kJ4uCzmHgBg"

async def main():
    async with websockets.connect(WS_URL, origin="https://melbet-ma.com") as ws:
        print("CONNECTED")
        await ws.send(json.dumps({"type": "ping"}))
        for i in range(5):
            try:
                msg = await asyncio.wait_for(ws.recv(), timeout=15)
                print("MSG:", msg[:300])
            except asyncio.TimeoutError:
                print("No message")
                break

asyncio.run(main())
