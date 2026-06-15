from playwright.sync_api import sync_playwright, expect

class homePage:

    def __init__(self,page):
     self.page=page
     self.searchbox= page.get_by_role("searchbox",name="Search Amazon.in")
     self.hembuger= page.locator("a#nav-hamburger-menu")
     self.accountlink= page.locator("//span[contains(text(),'Account & Lists')]")



     def waitingfor_searchboxvisible(self):
        self.searchbox.wait_for(status='visible',timeout=5000)

    def validation_tovisibletoseachbox(self):
        expect(self.searchbox).to_be_visible()

    def validate_titleofpage(self):
       expect(self.page).to_have_title("Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in")

    def validate_hemburgericon(self):
       expect(self.hembuger).to_be_visible()

    def account_link(self):
       self.account_link.click()
       
       
       

       

       
