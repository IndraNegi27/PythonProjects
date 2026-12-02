from time import sleep

from playwright.sync_api import Page, expect


def test_ui_validation(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option('stud')
    page.locator("#terms").check()
    page.get_by_role("button" , name="Sign In").click()
    #sleep(5)
    #to add two phone samsun NOte 8 and Blackberry from the listed items
    #need css locator here , from class name or command component to make that as object on ths page and then function around it
    # here app_card is the common locator and then filter out the items based on ather filter criteria

    Samsung= page.locator("app-card").filter(has_text="Samsung Note 8")
    Samsung.get_by_text("Add").click()

    Blakberry = page.locator("app-card").filter(has_text="Blackberry")
    Blakberry.get_by_role("button").click()

    # verify in checkout page two items as saved successfully
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
    print("Test pass")

# code snipet for navigating from one tab to another and locating a value and verify the value




def test_childwindowhandle(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    # for navigating from one page to another we need to create an except closeout handler
    with page.expect_popup() as newpage_info:
        #this will perform the function when a new page is invoked by script
        page.locator(".blinkingText").filter(has_text="Free Access").click() # new page
        childpage = newpage_info.value
        text = childpage.locator(".red").text_content()
        #print(text)
        # put the assertion on verifyiung the email value
        if "rahulshettyacademy.com" in text:
            print("test pass")
        else:
            print("test fail")

        #if  the above email field is dynamic , then we need to get the value form website and put an assertion
        #for that, follow this
        print(text)
        words = text.split("at") #it will split the sentence at "at" first occurance and store it as list 0 -> email us , 1--> mentor@rahulshettyacademy.com
        email = words[1].strip().split(" ")[0] # it will again split the sentance and store the email in first index and strip() will remove extra space from begining and end of the sentance.
        #print(email)
        assert email == "mentor@rahulshettyacademy.com"





