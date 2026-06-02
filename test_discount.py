import pytest
from discount import calculate_discount



# Valid Scenarios


def test_no_discount():
    assert calculate_discount(100, 0) == 100


def test_full_discount():
    assert calculate_discount(100, 100) == 0


def test_partial_discount():
    assert calculate_discount(200, 25) == 150


def test_float_inputs():
    assert calculate_discount(99.99, 10) == pytest.approx(89.991)



# None Input Tests


@pytest.mark.parametrize(
    "price, discount",
    [
        (None, 10),
        (100, None),
        (None, None),
    ],
)
def test_none_inputs(price, discount):
    with pytest.raises(ValueError, match="Inputs cannot be None"):
        calculate_discount(price, discount)



# Price Type Validation


@pytest.mark.parametrize(
    "price",
    [
        "100",
        [100],
        {"price": 100},
        (100,),
        True,
    ],
)
def test_invalid_price_type(price):
    with pytest.raises(TypeError, match="Price must be a number"):
        calculate_discount(price, 10)



# Discount Type Validation


@pytest.mark.parametrize(
    "discount",
    [
        "10",
        [10],
        {"discount": 10},
        (10,),
        False,
    ],
)
def test_invalid_discount_type(discount):
    with pytest.raises(TypeError, match="Discount must be a number"):
        calculate_discount(100, discount)



# Negative Value Tests


def test_negative_price():
    with pytest.raises(ValueError, match="Price cannot be negative"):
        calculate_discount(-100, 10)


def test_negative_discount():
    with pytest.raises(ValueError, match="Discount cannot be negative"):
        calculate_discount(100, -10)



# Discount Range Validation


def test_discount_greater_than_100():
    with pytest.raises(ValueError, match="Discount cannot exceed 100"):
        calculate_discount(100, 101)



# Edge Cases


def test_zero_price():
    assert calculate_discount(0, 50) == 0


def test_small_decimal_values():
    assert calculate_discount(0.01, 50) == pytest.approx(0.005)


def test_large_values():
    assert calculate_discount(1_000_000, 50) == 500_000