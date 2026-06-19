import asyncio
import json
import websockets
from datetime import datetime
import time

# Jis crypto coin ko monitor karna hy
COIN = "btcusdt"
WS_URL = f"wss://fstream.binance.com/ws/{COIN}@aggTrade"
VOLUME_LIMIT = 3.0 

async def run_crypto_bot():
    print("--------------------------------------------------")
    print(f"🚀 ARBSCAN BOT STARTED: Monitoring {COIN.upper()}...")
    print(f"⚡ Waiting for heavy volume spikes (> {VOLUME_LIMIT} {COIN.upper()})...")
    print("--------------------------------------------------")
    
    async with websockets.connect(WS_URL) as ws:
        while True:
            try:
                message = await ws.recv()
                tick = json.loads(message)
                
                price = float(tick['p'])
                quantity = float(tick['q'])
                is_seller_dominant = tick['m'] # True = Sell, False = Buy
                time_now = datetime.fromtimestamp(tick['T'] / 1000.0).strftime('%H:%M:%S.%f')[:-3]

                if quantity >= VOLUME_LIMIT:
                    if not is_seller_dominant:
                        print(f"🟢 [{time_now}] LONG ENTRY FIND! | Price: {price} | Vol: {quantity} {COIN.upper()} (Whale Bought!)")
                    else:
                        print(f"🔴 [{time_now}] SHORT ENTRY FIND! | Price: {price} | Vol: {quantity} {COIN.upper()} (Whale Sold!)")
                        
            except Exception as e:
                print(f"⚠️ Connection lost, reconnecting... Error: {e}")
                await asyncio.sleep(2)
                break

def main():
    while True:
        try:
            asyncio.run(run_crypto_bot())
        except KeyboardInterrupt:
            print("\n🛑 Bot stopped by user.")
            break
        except Exception as e:
            print(f"🔄 Restarting bot due to crash: {e}")
            time.sleep(2)
            continue

if __name__ == "__main__":
    main()
