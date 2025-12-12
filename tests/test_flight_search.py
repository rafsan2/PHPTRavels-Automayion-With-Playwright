import os, sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.sync_api import sync_playwright
from poms.php_travel_landing_page import PhpTravelLandingPage

def test_php_travel_flight_search():
    headless_mode = os.getenv("Headless", "True").lower() == "true"

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless = headless_mode,
            args = ["--start-maximized"],
            slow_mo = 1000
        )
        
        context = browser.new_context(viewport={"width": 1920, "height": 3080})
        page = context.new_page()

        landing_page = PhpTravelLandingPage(page)
        landing_page.navigateToPhpTravelsLandingPage()
        landing_page.verifyPageTitle()
        #landing_page.verifyPageUrl()

        browser.close()
  