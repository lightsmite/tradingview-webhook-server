import asyncio
import aiohttp

class tradingview_webhook_server:
    def __init__(self):
        self.running = False
    
    async def start(self):
        self.running = True
        while self.running:
            await asyncio.sleep(1)
