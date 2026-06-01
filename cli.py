import click
import logging

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import setup_logger

setup_logger()


@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--order-type", required=True)
@click.option("--quantity", required=True, type=float)
@click.option("--price", type=float)

def main(
    symbol,
    side,
    order_type,
    quantity,
    price
):

    try:

        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(quantity)
        validate_price(price)

        client = BinanceFuturesClient().get_client()

        manager = OrderManager(client)

        print("\nORDER SUMMARY")
        print(f"Symbol : {symbol}")
        print(f"Side   : {side}")
        print(f"Type   : {order_type}")
        print(f"Qty    : {quantity}")

        if order_type.upper() == "MARKET":

            result = manager.place_market_order(
                symbol,
                side,
                quantity
            )

        else:

            if price is None:
                raise ValueError(
                    "Price is required for LIMIT order"
                )

            result = manager.place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\nORDER SUCCESS")
        print(f"Order ID     : {result.get('orderId')}")
        print(f"Status       : {result.get('status')}")
        print(f"Executed Qty : {result.get('executedQty')}")

    except Exception as e:

        logging.error(str(e))

        print(f"\nORDER FAILED: {e}")


if __name__ == "__main__":
    main()