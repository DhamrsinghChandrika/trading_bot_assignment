import random
import time

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        print("🔄 Simulating API call...")

        time.sleep(1)

        # Fake response (like Binance)
        order = {
            "orderId": random.randint(100000, 999999),
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity if order_type == "MARKET" else 0,
            "avgPrice": price if price else "market price"
        }

        return order

    except Exception as e:
        return {"error": str(e)}