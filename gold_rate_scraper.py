from playwright.sync_api import sync_playwright

def get_gold_rate():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            args=["--start-maximized"]
        )

        context = browser.new_context()
        page = context.new_page()

        print("Opening GoodReturns Chennai Gold Rate page...")
        page.goto("https://www.goodreturns.in/gold-rates/chennai.html", timeout=6000000)

        # Wait for table to load
        page.wait_for_selector("table", timeout=60000)

        print("Extracting gold rate...\n")

        rows = page.locator("table tbody tr")
        count = rows.count()

        found = False

        for i in range(count):
            row_text = rows.nth(i).inner_text()

            if "22K" in row_text:
                print("💰 22K Gold Rate (Chennai):")
                print(row_text)
                print("-" * 40)
                found = True

            if "24K" in row_text:
                print("💰 24K Gold Rate (Chennai):")
                print(row_text)
                print("-" * 40)
                found = True

        if not found:
            print("⚠ Could not find gold rate in expected format.")
            print("Printing first 500 characters of page:")
            print(page.content()[:500])

        browser.close()

if __name__ == "__main__":
    get_gold_rate()