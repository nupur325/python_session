import asyncio
async def greet():
    print("Hello")
    await asyncio.sleep(4)
    print("Welcome to Asyncio")
# await greet() for jupyter notebook 
asyncio.run(greet())    #other than jupter