import pytest

@pytest.mark.smoke #inbuilt decorators, test_method few lines of codes  before and after
def test_sample_4():
    print("Inside sample one")
    assert True

@pytest.mark.regression
def test_sample_Reg5():
    print("Inside sample two")
    assert False

@pytest.mark.regression
def test_sample_Reg6():
    print("Inside sample three")
    assert True
