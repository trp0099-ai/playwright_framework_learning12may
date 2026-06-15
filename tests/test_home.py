from playwright.sync_api import sync_playwright, expect
import pytest
from page.home import homePage

@pytest.mark.home
def test_titlecheck(page,navigateAmazon):
    homepageobj=homePage(page)
    homepageobj.validation_tovisibletoseachbox()
    homepageobj.validate_titleofpage()

    #page.goto("https://www.amazon.in/")
    #page.wait_for_selector("input#twotabsearchtextbox",timeout=50000)
    # page.get_by_role("searchbox",name="Search Amazon.in").wait_for(state= "visible", timeout=50000)
    # expect(page).to_have_title('Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in')


@pytest.mark.home
def test_UI_validation(page,navigateAmazon):

    homepageobj = homePage(page)
    homepageobj.validate_hemburgericon()

    # #page.goto("https://www.amazon.in/")
    # expect(page.get_by_role("searchbox",name="Search Amazon.in")).to_be_visible()
    # expect(page.locator('a#nav-hamburger-menu')).to_be_visible()
    