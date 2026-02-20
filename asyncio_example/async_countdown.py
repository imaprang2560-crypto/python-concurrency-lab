import asyncio

async def countdown(name, time_sec):
    while time_sec > 0:
        print(f"{name}: {time_sec}")
        await asyncio.sleep(1)
        time_sec -= 1
    print(f"{name} finished")

async def main():
    await asyncio.gather(
        countdown("Timer A", 5),
        countdown("Timer B", 3)
    )

asyncio.run(main())