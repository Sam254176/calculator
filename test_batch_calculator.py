from batch_calculator import process_calculation
from calculator import add,subtract, multiply, divide, CircleArea

def test_process_calculation():
	assert process_calculation("add","4","6") == ("OK",10,"")
