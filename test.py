import asyncio
from time import sleep
async def main():
   print("sleeping")
   await asyncio.sleep(2)
   print("done")
   name=input("Enter your name")
   print("Thanks",name)


asyncio.run(main())