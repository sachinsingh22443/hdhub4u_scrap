# myfx.py  → AB SE YEHI FILE CHALANA HAI

import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def main():
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            "myfxbook_session_saved",
            headless=True
        )
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto("https://www.myfxbook.com/community/suggestion-box/8,1")
        await page.wait_for_timeout(4000)

        html = await page.content()
        soup = BeautifulSoup(html, 'html.parser')

        if "Just a moment" in html or "403" in html:
            print("Session expire ho gayi – ek baar Chrome mein khol ke band kar do")
        else:
            print("BHAI HO GAYA — REAL PAGE AA GAYA!")
            print("Title →", soup.title.text.strip())
            print("\nPehle 10 threads:")
            for i, t in enumerate(soup.find_all('div', class_='forumThreadRow')[:10], 1):
                title = t.find('a', class_='threadTitle')
                print(f"{i}. {title.get_text(strip=True) if title else 'No title'}")

        await context.close()

asyncio.run(main())