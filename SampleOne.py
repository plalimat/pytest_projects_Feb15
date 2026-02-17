import pytest

@pytest.mark.smoke #inbuilt decorators, test_method few lines of codes  before and after
def test_sample_one():
    print("Inside sample one")
    assert True

@pytest.mark.smoke
def test_sample_Reg1():
    print("Inside sample two")
    assert False

@pytest.mark.regression
def test_sample_Reg2():
    print("Inside sample two")
    assert False
@pytest.mark.regression
def test_sample_Reg3():
    print("Inside sample three")
    assert False

@pytest.mark.regression
def test_sample_Reg4():
    print("Inside sample four")
    assert True
