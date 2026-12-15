import pytest
from calculator import square
def test_positive():
    assert square(2) == 4
    assert square(3) == 9
def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9
def test_zero():
    assert square(0) == 0
  
#if string is entered by user then type error handling raises is in pytest library function so we nee dto import pytest  
def test_str():
    with pytest.raises(TypeError):
        square("cat")
    



# def test_square():
#     assert square(2) == 4
#     assert square(3) == 9
#     assert square(-2) == 4
#     assert square(-3) == 9
#     assert square(0) == 0
    
# from calculator import square

# def main():
#     test_square()
    
# def test_square():
#     try:
#        assert square(2) == 4
#     except AssertionError:
#         print("2 squared was not 4")
#     try:
#         assert  square(3) == 9
#     except AssertionError:
#         print("3 squared was not 9")
        
#     try:
#             assert  square(-2) == 4
#     except AssertionError:
#             print("-2 squared was not 4")
#     try:
#             assert  square(-3) == 9
#     except AssertionError:
#             print("-3 squared was not 9")
#     try:
#             assert  square(0) == 0
#     except AssertionError:
#             print("0 squared was not 0")
        
# if __name__=="__main__":
#     main()


# python -m pytest test_calculator.py