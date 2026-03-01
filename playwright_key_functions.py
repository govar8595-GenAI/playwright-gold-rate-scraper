from playwright.async_api import async_playwright #mandatory to use this line to import api and to use playwright this line should be writen in first 
import asyncio

async def playwright_function():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)#headless=False → opens visible browser (GUI mode)
        pages = await browser.new_page()

        #navigation
        await pages.goto("https://www.redbus.in")

        await pages.wait_for_timeout(10000) 
        await browser.close()

        

if __name__ == "__main__":
    asyncio.run(playwright_function())
            
    