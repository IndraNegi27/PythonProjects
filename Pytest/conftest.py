import pytest

#conffile is used to store all the fixture in one single place , if the fixture information
# is not present in a file , it checks the conftest file and use the value store here
#for running all file together there should be some linkage and then run them in terminal using CLI .
#pytest can link only file with "test" prefix to link it together
#fixtures : which is used to create a function reusable in pytest
#fixture scope = function meaning the condition should be checked before every test.
#scope = class is used when the whole file is defined as single class
# Scope = "session" means it will call the function only once for all the file like opening the browser , deleting the test etc.

#example of session scope

@pytest.fixture(scope ="session")
def presetupwork():
    print("This is precondition check for browser setup")