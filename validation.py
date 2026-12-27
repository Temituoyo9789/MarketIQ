import math


def validate_text(value:str, field_name:str)->str:
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_positive_number(value:str, field_name:str)->float:
    try:
        number = float(value)

    except ValueError:
        raise ValueError(f"{field_name} must be a valid number.")

    if not math.isfinite(number) or number <= 0:
        raise ValueError(f"{field_name} must be finite and greater than zero.")

    return number


def validate_nonnegative_number(value:str, field_name:str)->float:
    try:
        number = float(value)

    except ValueError:
        raise ValueError(f"{field_name} must be a valid number.")

    if not math.isfinite(number) or number < 0:
        raise ValueError(f"{field_name} must be finite and non-negative.")

    return number


def validate_listing_id(value:str)->int:
    try:
        listingID = int(value)

    except ValueError:
        raise ValueError("Listing ID must be an integer.")

    if listingID <= 0:
        raise ValueError("Listing ID must be greater than zero.")

    return listingID