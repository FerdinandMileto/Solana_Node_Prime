import asyncio
from src.etl.collector import SolanaCollector
from prometheus_client import start_http_server
from loguru import logger

async def main():
    # 1. Iniciar servidor de métricas (Puerto 8000)
    start_http_server(8000)
    logger.success("Métricas de Prometheus iniciadas en puerto 8000")

    # 2. Configurar el objetivo (Ejemplo: SOL)
    TARGET = "So11111111111111111111111111111111111111112"
    
    # 3. Lanzar la unidad de recolección
    collector = SolanaCollector(TARGET)
    await collector.start_patrol()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.warning("Operación abortada por el Ingeniero.")
