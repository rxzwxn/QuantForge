"""
Data downloader module

This module is responsible for downloading the sitorical market data from
cyrptocurrency exchanges.

"""

import ccxt

class DataDownloader:
    """
    Downloads historical data from cryptocurrency exchange
    """
    def __init__(self, exchange_name: str = "binance"):
        """
        Create a downloader connected to a crypto exchange.
        
        Parameters
        ----------
        exchange_name : str
            Name of the exchange (default: Binance)
        """

        self.exchange_name = exchange_name

   