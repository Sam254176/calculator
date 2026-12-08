from batch_calculator import process_calculation
from calculator import add,subtract, multiply, divide, CircleArea

def test_process_calculation_add():
	assert process_calculation("add","4","6") == ("OK",10,"")
def test_process_calculation_subtract():
        assert process_calculation("subtract","10","6") == ("OK",4,"")
def test_process_calculation_multiply():
        assert process_calculation("multiply","2","4") == ("OK",8,"")
def test_process_calculation_divide():
        assert process_calculation("divide","10","2") == ("OK",5,"")
def test_process_calculation_add_negatives():
        assert process_calculation("add","10","-2") == ("OK",8,"")
def test_process_calculation_add_white_space():
        assert process_calculation("add", " 10 ", "2") == ("OK",12,"")
def test_process_calculation_add_decimal():
        assert process_calculation("add", " 10 ", "2.2") == ("OK",12.2,"")
def test_process_calculation_invalid_operation_error():
        assert process_calculation("eee","10","-2") == ("ERROR","","UNKOWN_OPERATION")
def test_process_calculation_invalid_number_error():
        assert process_calculation("add","a","2") == ("ERROR","","INVALID_NUMBER")
def test_process_calculation_zero_divide_error():
        assert process_calculation("divide","10","0") == ("ERROR","","DIVISION_BY_ZERO")
