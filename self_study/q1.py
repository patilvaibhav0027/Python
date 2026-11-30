import asyncio

async def greet():
    print("Hello")
    await asyncio.sleep(4)
    print("welcome to asyncio")

asyncio.run(greet())
# await greet