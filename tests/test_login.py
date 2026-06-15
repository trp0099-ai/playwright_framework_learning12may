from page.home import homePage
import pytest

@pytest.mark.home
def poistive_login(page,navigateAmazon):
    homepageobj = homePage(page)
    homepageobj.account_link()

