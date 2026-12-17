from errors import InvalidAmountError


def validate_positive_number(number: int | float, allow_zero: bool = False) -> float:
    if isinstance(number, bool) or not isinstance(number, (int, float)):
        raise TypeError("Entered value must be a valid number.")
    if allow_zero:
        if number < 0:
            raise InvalidAmountError("Number cannot be negative.")
    else:
        if number <= 0:
            raise InvalidAmountError("Number must be greater than zero.")
    return number


def validate_account_id(acc_no: int) -> int:
    if isinstance(acc_no, bool) or not isinstance(acc_no, int):
        raise TypeError("Account ID must be an integer.")
    if acc_no <= 0:
        raise InvalidAmountError("Account ID must be greater than zero.")
    return acc_no
