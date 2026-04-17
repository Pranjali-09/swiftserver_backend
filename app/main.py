from fastapi import FastAPI, WebSocket
from app.routers import auth, restaurant, menu, cart, order

app = FastAPI(
    title="SwiftServer API",
    description="Backend services for the SwiftServer food delivery application.",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(restaurant.router)
app.include_router(menu.router)
app.include_router(cart.router)
app.include_router(order.router)

@app.get("/")
def root():
    return {"message": "SwiftServer Backend Running"}
active_connections = {}

@app.websocket("/ws/orders/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int):

    await websocket.accept()
    if user_id not in active_connections:
        active_connections[user_id] = []


    active_connections[user_id].append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except:

        active_connections[user_id].remove(websocket)