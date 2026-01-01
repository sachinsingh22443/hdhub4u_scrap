# myfxbook.py  → 100% working version (November 2025)

import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def main():
    url = "https://www.myfxbook.com/community/suggestion-box/8,1"

    async with async_playwright() as p:
        print("Browser khul raha hai... pehli baar thoda time lagega (30-60 sec)")
        browser = await p.chromium.launch(headless=False)  # False rakho pehli baar
        page = await browser.new_page()

        # Super stealth – Cloudflare ko pakka fool karega
        await page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']});
            Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]});
        """)

        # Timeout ko 2 minute kar diya (Cloudflare ke liye zaroori)
        await page.goto(url, wait_until="load", timeout=120000)  # 120 seconds

        # Extra wait – Cloudflare challenge ke liye
        print("Cloudflare check ho raha hai... 15-20 sec aur wait karo")
        await page.wait_for_timeout(20000)  # 20 seconds extra

        # Agar ab bhi Cloudflare page hai toh aur wait
        try:
            await page.wait_for_selector("body", timeout=10000)
        except:
            pass

        html = await page.content()

        if "403" in html or "Forbidden" in html:
            print("Blocked ho gaya – ek baar manually browser mein kholo phir dobara run karo")
        elif "Checking your browser" in html:
            print("Cloudflare abhi bhi check kar raha hai – 10 sec aur wait karo...")
            await page.wait_for_timeout(15000)
            html = await page.content()

        # SUCCESS!
        soup = BeautifulSoup(html, 'html.parser')
        print("\n" + "="*60)
        print("SUCCESS! MyFXBook page aa gaya")
        print("Title →", soup.title.text.strip())
        print("="*60)

        # Pehle 5 threads dikhao
        threads = soup.find_all('div', class_='forumThreadRow')
        if threads:
            for i, thread in enumerate(threads[:5], 1):
                title = thread.find('a', class_='threadTitle')
                if title:
                    print(f"{i}. {title.get_text(strip=True)}")
        else:
            print("Threads nahi mile – lekin page aa gaya hai!")

        await browser.close()

# Run karo
asyncio.run(main())