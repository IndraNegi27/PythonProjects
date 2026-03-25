import time

from playwright.async_api import Playwright
from playwright.sync_api import Page, expect


def test_playwright(playwright):
    print("This is the test to call playwright fixture")
    browser = playwright.chromium.launch(headless=False) #headless = false will display automation run like opening the browser etc
    # headless = True is useful when we are running the nightly scheduled run or remote run with faster execution speed.

    context = browser.new_context() #context mean opening new incognito mode
    page = context.new_page()
    page.goto("https://www.google.com")

# in real life scenrio we use Page fixture from api-sync module which generally runs headless
# we use it for schedule and faster run where no need to view the run.

def test_playwrightcostcut(page:Page):
    page.goto("https://www.google.com")

# to run the above which view , 1 edit config run with additional argument as --headed
#from terminal command with --headed

#first playwright program for login and locators
def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("stud")
    page.locator("#terms").check()
    page.get_by_role("link",name="terms and conditions").click()
    page.get_by_role("button",name="Sign In").click()
    time.sleep(5)
#Program to check the flow with invalid user credntials

def test_Failedlogin1(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@in")
    page.get_by_role("combobox").select_option("stud")
    page.locator("#terms").check()
    page.get_by_role("link",name="terms and conditions").click()
    page.get_by_role("button",name="Sign In").click()
    #assertion for error message , playwright has auto-wait for element visibility, stable, enable, editable
    # make sure the error txt is same, expect keyword is for expected behavior
    expect(page.get_by_text("Incorrect username/password")).to_be_visible()
    #time.sleep(5)

#how to execute the same in firefox browser
def test_firefox1(playwright:Playwright):
    firefoxbrowser = playwright.firefox
    browser = firefoxbrowser.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com")

