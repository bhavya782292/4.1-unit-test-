# Unit Test Overdrive

## Objective

Use AI to generate a comprehensive pytest test suite with 100% branch coverage, including positive tests, negative tests, edge cases, and error handling.

---

## Function Under Test

```python
def calculate_discount(price, discount_percentage):
    if price is None or discount_percentage is None:
        raise ValueError("Inputs cannot be None")

    if not isinstance(price, (int, float)):
        raise TypeError("Price must be a number")

    if not isinstance(discount_percentage, (int, float)):
        raise TypeError("Discount must be a number")

    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount_percentage < 0:
        raise ValueError("Discount cannot be negative")

    if discount_percentage > 100:
        raise ValueError("Discount cannot exceed 100")

    return price - (price * discount_percentage / 100)
```

---

## Prompt Used

```text
Generate a pytest test suite for the following Python function.

Requirements:
- Achieve 100% branch coverage
- Test all valid scenarios
- Test all error conditions
- Include negative tests
- Include None inputs
- Include data type mismatches
- Include edge cases
- Organize tests clearly
```

---

## Test Coverage

The generated test suite covers:

* Valid discount calculations
* Zero discount
* Full discount
* None inputs
* Invalid data types
* Negative values
* Discount greater than 100%

---

## Expected Result

```text
10 passed
```

---

## Key Learnings

* AI can generate comprehensive unit tests.
* Branch coverage ensures every code path is tested.
* Negative tests improve software reliability.
* Automated testing helps catch errors early in development.
