import json
from playwright.sync_api import Page

class PhpTravelLandingPage:

    def __init__(self, page : Page, data_file = "testdata/phptravel_landing_page.json"):
        self.page = page

        with open(data_file, 'r') as file:
            self.data = json.load(file)

    def navigateToPhpTravelsLandingPage(self):
        self.page.goto(self.data['url'])

    def verifyPageTitle(self):
        return self.page.title()

    #def verifyPageUrl(self):
        #return self.page.url()