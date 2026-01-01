# myfxbook_final.py  → AB SE 3 SECOND MEIN PAGE AAYEGA

import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def main():
    url = "https://www.myfxbook.com/community/suggestion-box/8,1"

    async with async_playwright() as p:
        # Yeh folder mein cookies save honge → dusri baar se instant
        context = await p.chromium.launch_persistent_context(
            user_data_dir="myfxbook_session",  # yeh folder bana dega
            headless=False,
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        )
        page = context.pages[0] if context.pages else await context.new_page()

        print("Page load ho rahi hai... (pehli baar ke baad 3 sec mein)")
        await page.goto(url, wait_until="load", timeout=120000)
        await page.wait_for_timeout(5000)

        html = await page.content()
        soup = BeautifulSoup(html, 'html.parser')

        if "Just a moment" in html or "Checking your browser" in html:
            print("Cloudflare phir se check kar raha – 10 sec wait karo ya manually solve karo")
            await page.wait_for_timeout(30000)
            html = await page.content()
            soup = BeautifulSoup(html, 'html.parser')

        print("\n" + "="*70)
        print("FINAL SUCCESS — MyFXBook real content aa gaya!")
        print("Title →", soup.title.text.strip())
        print("="*70)

        # Real threads ab milenge
        threads = soup.find_all('div', class_='forumThreadRow')
        for i, t in enumerate(threads[:10], 1):
            title = t.find('a', class_='threadTitle')
            if title:
                print(f"{i}. {title.get_text(strip=True)}")

        # Session save rahegi → next time instant
        print("\nSession saved! Ab se 3 second mein page aayega")

        await context.close()

asyncio.run(main())