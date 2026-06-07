import pytest
from typing import Union
from app.operations import Operations

# We define a type alias 'Number' that can be either an integer or a float. This is useful for type hinting in our functions.   
Number = Union[int, float]

# Unit Tests for the addition method

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 8),          # Test addition with integers
        (0, 0, 0),          # Test addition with zeros
        (-1, 1, 0),         # Test addition with floats
        (2.5, 3.5, 6.0),    # Test addition with floats
        (-2.5, 3.5, 1.0),   # Test addition with negative and positive floats
    ],
    ids=[
        "add_two_positive_integers",
        "add_two_zeros",
        "add_negative_and_positive_integer",
        "add_two_positive_floats",
        "add_negative_float_and_positive_float",
    ]
)

def test_addition(a: Number, b: Number, expected: Number) -> None:
    """Test the addition operation with parameterization."""
    # Create an instance of the Operations class and call the addition method with the provided parameters.
    result = Operations.addition(a, b)
    # Assert that the result of the addition is equal to the expected value. If not, raise an AssertionError with a message.
    assert result == expected, f"Expected({a},{b}) to be {expected}, but got {result}"
  
#Unit Tests for the subtraction method

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),          # Test subtraction with integers
        (0, 0, 0),          # Test subtraction with zeros
        (-1, 1, -2),        # Test subtraction with negative and positive integers
        (2.5, 3.5, -1.0),   # Test subtraction with positive floats
        (-2.5, 3.5, -6.0),  # Test subtraction with negative and positive floats
        (-10.5, -5.5, -5.0) # Test subtraction with two negative floats
    ],
    ids=[
        "subtract_two_positive_integers",
        "subtract_two_zeros",
        "subtract_negative_and_positive_integer",
        "subtract_two_positive_floats",
        "subtract_negative_float_and_positive_float",
        "subtract_two_negative_floats",
    ]
)

def test_subtraction(a: Number, b: Number, expected: Number) -> None:
    """Test the subtraction operation with parameterization."""
    # Create an instance of the Operations class and call the subtraction method with the provided parameters.
    result = Operations.subtraction(a, b)
    # Assert that the result of the subtraction is equal to the expected value. If not, raise an AssertionError with a message.
    assert result == expected, f"Expected subtraction({a},{b}) to be {expected}, but got {result}"

# Unit Tests for the multiplication method

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 15),            # Test multiplication with positive integers
        (0, 0, 0),             # Test multiplication with zeros
        (-1, 1, -1),           # Test multiplication with negative and positive integers
        (2.5, 3.5, 8.75),      # Test multiplication with positive floats
        (-2.5, 3.5, -8.75),    # Test multiplication with negative and positive floats
        (-10.5, -5.5, 57.75)   # Test multiplication with two negative floats
    ],
    ids=[
        "multiply_two_positive_integers",
        "multiply_two_zeros",
        "multiply_negative_and_positive_integer",
        "multiply_two_positive_floats",
        "multiply_negative_float_and_positive_float",
        "multiply_two_negative_floats",
    ]
)

def test_multiplication(a: Number, b: Number, expected: Number) -> None:
    """Test the multiplication operation."""
    # Call the multiplication method from the Operations class with the provided parameters and store the result.
    result = Operations.multiplication(a, b)
    # Assert that the result of the multiplication is equal to the expected value. If not, raise an AssertionError with a message.
    assert result == expected, f"Expected multiplication({a},{b}) to be {expected}, but got {result}"

# Unit Tests for the division method

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),           # Test division with positive integers
        (0, 1, 0),            # Test division with zero numerator
        (-10, 2, -5),         # Test division with negative numerator
        (-6, -3, 2),          # Test division with two negative integers
        (2.5, 0.5, 5.0),      # Test division with positive floats
        (-2.5, 0.5, -5.0),    # Test division with negative numerator and positive denominator
        (-10.5, -5.5, 1.9090909090909090909090909090909)    # Test division with two negative floats
    ],
    ids=[
        "divide_two_positive_integers",
        "divide_zero_numerator",
        "divide_negative_numerator",
        "divide_two_negative_integers",
        "divide_two_positive_floats",
        "divide_negative_numerator_and_positive_denominator",
        "divide_two_negative_floats",
    ]
)

def test_division_positive(a: Number, b: Number, expected: Number) -> None:
    """Test the division operation with valid inputs."""
    # Call the division method from the Operations class with the provided parameters and store the result.
    result = Operations.division(a, b)
    # Assert that the result of the division is equal to the expected value. If not, raise an AssertionError with a message.
    assert result == expected, f"Expected division({a},{b}) to be {expected}, but got {result}"

# Negative Test Case: Division by Zero

@pytest.mark.parametrize(
    "a, b",
    [
        (10, 0),            # Test division by zero with positive integer
        (-10, 0),           # Test division by zero with negative integer
        (2.5, 0),           # Test division by zero with positive float
        (-2.5, 0),          # Test division by zero with negative float
        (0, 0),             # Test division by zero with zero numerator
    ],
    ids=[
        "divide_positive_integer_by_zero",
        "divide_negative_integer_by_zero",
        "divide_positive_float_by_zero",
        "divide_negative_float_by_zero",
        "divide_zero_by_zero",    
    ]
)           

def test_division_by_zero(a: Number, b: Number) -> None:
    # Use pytest's context manager to check for a ValueError when attempting to divide by zero. The 'match' parameter checks that the error message is correct.
    with pytest.raises(ValueError, match="Division by zero is not allowed.") as excinfo:
        Operations.division(a, b)
    # Assert that the error message contains the expected message. If not, raise an AssertionError with a message showing what we got instead.
    assert "Division by zero is not allowed."in str(excinfo.value), \
        f"Expected error message 'Division by zero is not allowed.', but got {excinfo.value}"