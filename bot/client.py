"""
Binance Futures Testnet client wrapper.

Loads API credentials from .env and returns a configured
python-binance Client pointing at the testnet endpoint.
"""

import os
import time
import logging

from dotenv import load_dotenv
from binance.client import Client

logger = logging.getLogger("trading_bot")

# Binance Futures Testnet base URLs
FUTURES_TESTNET_URL = "https://testnet.binancefuture.com"


def _sync_server_time(client: Client) -> None:
    """
    Synchronise local clock with Binance server time.

    Calculates the offset between local time and the server's time
    and stores it on the client so that all subsequent signed
    requests use the corrected timestamp.
    """
    try:
        server_time = client.futures_time()
        server_ts = server_time["serverTime"]
        local_ts = int(time.time() * 1000)
        client.timestamp_offset = server_ts - local_ts
        logger.info(
            "Time synchronised with server (offset: %d ms).",
            client.timestamp_offset,
        )
    except Exception as exc:
        logger.warning("Could not sync server time: %s. Continuing anyway.", exc)


def get_futures_client() -> Client:
    """
    Create and return a Binance Client configured for Futures Testnet.

    Raises:
        EnvironmentError: If API key or secret is missing from .env.

    Returns:
        Configured binance.client.Client instance.
    """
    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise EnvironmentError(
            "BINANCE_API_KEY and BINANCE_API_SECRET must be set in the .env file. "
            "See .env.example for reference."
        )

    client = Client(api_key, api_secret, testnet=True)

    # Override the futures base URL to point at the testnet
    client.FUTURES_URL = FUTURES_TESTNET_URL + "/fapi"

    # Sync local clock with Binance server to avoid timestamp errors
    _sync_server_time(client)

    logger.info("Binance Futures Testnet client initialised successfully.")
    return client
