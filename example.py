import asyncio
import os
from deribit import DeribitClient

# Set your credentials here or in env vars
CLIENT_ID = os.getenv("DERIBIT_CLIENT_ID")
CLIENT_SECRET = os.getenv("DERIBIT_CLIENT_SECRET")

async def main():
    # Initialize client (uses Testnet by default if testnet=True)
    client = DeribitClient(CLIENT_ID, CLIENT_SECRET, testnet=False)
    
    print("--- REST Example ---")
    try:
        # Fetch instruments via REST
        instruments = await client.rest.get_instruments("BTC")
        print(f"Found {len(instruments)} BTC instruments via REST.")
        
        # Get Order Book
        if instruments:
            inst = instruments[0]["instrument_name"]
            book = await client.rest.get_order_book(inst)
            print(f"Order Book for {inst}: Best Bid={book.get('best_bid_price')}, Best Ask={book.get('best_ask_price')}")
            
    except Exception as e:
        print(f"REST Error: {e}")

    print("\n--- WebSocket Example ---")
    
    # Callback for updates
    def on_trade_update(data):
        # data is a list of trades
        for trade in data:
            print(f"[WS] Trade: {trade['instrument_name']} @ {trade['price']}")

    await client.ws.connect()
    
    # Subscribe to recent BTC trades
    # Note: Just picking one for demo.
    demo_inst = "BTC-PERPETUAL" 
    print(f"Subscribing to trades for {demo_inst}...")
    
    await client.ws.subscribe([f"trades.{demo_inst}.100ms"], on_trade_update)
    
    # Keep connection open for a few seconds
    print("Listening for 5 seconds...")
    await asyncio.sleep(5)
    
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())

