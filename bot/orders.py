from bot.client import get_client
from bot.logging_config import logger

client = get_client()


def place_order(symbol, side, order_type, quantity, price=None):
    try:

        logger.info(
            f"Order Request -> Symbol={symbol}, Side={side}, Type={order_type}, Qty={quantity}, Price={price}"
        )

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        # LIMIT orders need a price
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)

        logger.info(f"API Response -> {response}")

        return response

    except Exception as e:
        logger.error(f"Error -> {str(e)}")
        raise