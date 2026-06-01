import logging

class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        logging.info(
            f"MARKET REQUEST | "
            f"symbol={symbol} "
            f"side={side} "
            f"qty={quantity}"
        )

        response = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(
            f"MARKET RESPONSE | {response}"
        )

        return response

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        logging.info(
            f"LIMIT REQUEST | "
            f"symbol={symbol} "
            f"side={side} "
            f"qty={quantity} "
            f"price={price}"
        )

        response = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logging.info(
            f"LIMIT RESPONSE | {response}"
        )

        return response