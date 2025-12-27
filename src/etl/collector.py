import asyncio
import requests
from loguru import logger
from prometheus_client import Gauge
from src.core.database import DatabaseManager

# Metrics
METRIC_PRICE = Gauge('alpha_prime_price', 'Current token price USD', ['mint'])

class SolanaCollector:
    """
    ETL Engine Module - Focused on Data Ingestion and Transformation
    """
    def __init__(self, mint_address: str):
        self.mint = mint_address
        self.db = DatabaseManager()

    async def fetch_onchain_data(self):
        url = f"https://api.dexscreener.com/latest/dex/tokens/{self.mint}"
        try:
            # En un entorno Senior, usaríamos aiohttp aquí para asincronía real, 
            # pero mantendremos requests por simplicidad en este sprint
            response = requests.get(url, timeout=10)
            return response.json()
        except Exception as e:
            logger.error(f"Extraction Error for {self.mint}: {e}")
            return None

    def process_and_store(self, raw_data):
        if not raw_data or 'pairs' not in raw_data or not raw_data['pairs']:
            return

        pair = raw_data['pairs'][0]
        price = float(pair.get('priceUsd', 0))
        liquidity = float(pair.get('liquidity', {}).get('usd', 0))
        
        # Log to Database
        query = """
            INSERT INTO token_metrics_history (mint_address, price_usd, liquidity_usd)
            VALUES (%s, %s, %s)
        """
        self.db.execute_query(query, (self.mint, price, liquidity))
        
        # Update Health/Metrics
        METRIC_PRICE.labels(mint=self.mint).set(price)
        logger.info(f"Ingested data for {self.mint}: ${price}")

    async def start_patrol(self):
        logger.info(f"Collector Patrol started for {self.mint}")
        while True:
            data = await self.fetch_onchain_data()
            self.process_and_store(data)
            await asyncio.sleep(15)
