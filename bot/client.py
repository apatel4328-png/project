from dotenv import load_dotenv
from binance.client import Client
import os

load_dotenv()

class BinanceFuturesClient:

    def __init__(self):

        self.client = Client(
            os.getenv("BINANCE_API_KEY"),
            os.getenv("BINANCE_SECRET_KEY")
        )

        self.client.FUTURES_URL = (
            "https://testnet.binancefuture.com/fapi"
        )

    def get_client(self):
        return self.client