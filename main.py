from flask import Flask, request
import asyncio
import websockets
import json


app = Flask(__name__)
OBS_URI = "ws://localhost:4455"

async def toggle_obs_recording():
    async with websockets.connect(OBS_URI) as ws:
        hello = await ws.recv()
        await ws.send(json.dumps({"op": 1, "d": {"rpcVersion": 1}}))
        await ws.recv()
        await ws.send(json.dumps({
            "op": 6,
            "d": {"requestType": "ToggleRecord", "requestId": "1"}
        }))
        return await ws.recv()

@app.route("/toggle", methods=["POST"])
def toggle():
    asyncio.run(toggle_obs_recording())
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
