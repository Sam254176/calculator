"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    #try:
    operation = operation.strip()
    #except ValueError:
        #print("please use a string value for the operation")
    try:
        a_text = float(a_text.strip())
    except ValueError:
        print("please use a integer/float value for the first number")
        status = "ERROR"
        result = ""
        error_code = "INVALID NUMBER"
        return(status, result, error_code)
    try:
        b_text = float(b_text.strip())
    except ValueError:
        print("please use a integer/float value for the second number")
        status = "ERROR"
        result = ""
        error_code = "INVALID NUMBER"
        return(status, result, error_code)
    if operation == "add":
        status = "OK"
        result = add(a_text,b_text)
        error_code = ""
    elif operation == "subtract":
        status = "OK"
        result = subtract(a_text,b_text)
        error_code = ""
    elif operation == "multiply":
        status = "OK"
        result = multiply(a_text,b_text)
        error_code = ""
    elif operation == "divide":
        if b_text != 0:
            status = "OK"
            result = divide(a_text,b_text)
            error_code = ""
        else:
            status = "ERROR"
            result = ""
            error_code = "DIVISION_BY_ZERO"
    else:
        error_code = "UNKOWN_OPERATION"
        result = ""
        status = "ERROR"



    return(status, result, error_code)
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    raise NotImplementedError("Complete process_calculation for the coursework")
