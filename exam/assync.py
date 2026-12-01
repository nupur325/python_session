import asyncio
async def task(name): #async def defines a coroutine
    print('start ',name)
    await asyncio.sleep(2) #await pauses that coroutine while waiting
    print("end ",name)
async def main():
    await asyncio.gather( #runs multiple awaitable concurrently
        task('A'),
        task('B')
    )
asyncio.run(main()) #starts event loop

# Multithreading	asyncio
# Uses threads	Uses coroutines
# threading.Thread()	async def
# start() and join()	await and asyncio.run()
# Useful for I/O tasks	Useful for many concurrent I/O tasks