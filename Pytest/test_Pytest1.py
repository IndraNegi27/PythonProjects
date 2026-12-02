import pytest


#fixtures : which is used to create a function reusable in pytest
#fixture scope = function meaning the condition should be checked before every test.
#scope = class is used when the whole file is defined as single class

# in pytest setup instruction can be wrttren together with teardown or test data remoal activities in
#single fixture and it can be done be using "yeild" keyword

@pytest.fixture(scope ="module")
def prework():
    print("This is precondition check for login setup")
    yield
    print("This is precondition check for logout setup")

@pytest.mark.smoke
def test_initalcheck(prework):
    print("This is the first test")

#fixture can be specified with scope function and module. When we want to execute certain function like open browser at starting and then run all different set of test then scope would be module'
def test_secondchek(presetupwork):
    print("This is the second test")