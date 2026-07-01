from dotenv import load_dotenv
import os
from binance.client import Client

# Load the .env file
load_dotenv()

def get_client():
    """
    Creates and returns a Binance Futures Testnet client.
    """

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    client = Client(api_key, api_secret)

    # Tell the client to use the Futures Testnet
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client