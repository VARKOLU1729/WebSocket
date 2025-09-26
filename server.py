import asyncio
import websockets
import os

connected_clients = set()

async def handle_client(websocket):
    # Add the new client to the set of connected clients
    connected_clients.add(websocket)
    try:
        # Listen for messages from the client
        async for message in websocket:
            # Broadcast the message to all other connected clients
            for client in connected_clients:
                    await client.send(message)
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        # Remove the client from the set of connected clients
        connected_clients.remove(websocket)

# Main function to start the WebSocket server
async def main():
    port = int(os.environ.get("PORT", 12345))
    async with websockets.serve(handle_client, '0.0.0.0', port):
        await asyncio.Future()  

# Run the server
if __name__ == "__main__":
    asyncio.run(main())