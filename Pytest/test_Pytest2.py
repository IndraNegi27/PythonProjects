import pytest


#fixtures can also be used for resturnig value and assrtion in pytest, say chceking if url is up or not
def test_thirdcheck(presetupwork):
    print("This is the third test")

@pytest.fixture(scope="function")
def secondcheck():
    print("Browser is up and running")
    return "pass"
@pytest.mark.smoke
def test_fourthcheck(presetupwork, secondcheck):
    print("This is the fourth test")
    assert secondcheck == "pass"
@pytest.mark.skip
def test_fifthcheck(secondcheck):
    print("This is the fifth test")
    assert secondcheck== "fail"
# this test will fail with AssertionError