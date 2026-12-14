import pytest

@pytest.fixture(scope="function")
def preWork():
    print("This is browser instance")
    yield
    print ("This is tear down")
    #return "fail"
    


@pytest.mark.smoke1
def test_initialCheck(preWork, user):
    print("This is first pytest")

@pytest.mark.smoke2
def test_laterChecks(preWork):
    print("this is the second function")
    assert preWork == "fail"

@pytest.mark.skip
def test_laterChecks(preWork):
    print("this is the second function")
    assert preWork == "fail"

