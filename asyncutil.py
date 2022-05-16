import asyncio
from concurrent.futures import ThreadPoolExecutor

class AsyncUtil:
    @staticmethod
    async def gather(*tasks):
        return await asyncio.gather(*tasks)
    
    @staticmethod
    async def sleep(seconds):
        await asyncio.sleep(seconds)
    
    @staticmethod
    def run_sync(func, *args, executor=None):
        loop = asyncio.get_event_loop()
        return loop.run_in_executor(executor, func, *args)
    
    @staticmethod
    async def wait_for(coro, timeout):
        return await asyncio.wait_for(coro, timeout=timeout)
    
    @staticmethod
    def create_task(coro):
        return asyncio.create_task(coro)
    
    @staticmethod
    async def run_async(func, *args):
        executor = ThreadPoolExecutor()
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(executor, func, *args)
        executor.shutdown(wait=False)
        return result

async def fetch_data(url):
    await asyncio.sleep(1)
    return {'url': url, 'data': 'sample'}

async def main():
    tasks = [fetch_data(f'url{i}') for i in range(5)]
    results = await AsyncUtil.gather(*tasks)
    for r in results:
        print(r)

if __name__ == '__main__':
    asyncio.run(main())
