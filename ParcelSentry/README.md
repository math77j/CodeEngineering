# ParcelSentry - Package Sorting System

A Python implementation of an automated package sorting system for ParcelSentry's robotic factory. This solution categorizes packages into three stacks based on their physical dimensions and mass.

## Overview

The `sort()` function determines which stack a package should be dispatched to based on:
- **Volume**: Width × Height × Length
- **Mass**: Package weight in kilograms
- **Individual Dimensions**: Maximum dimension size

## Categorization Rules

### Bulky Package
A package is considered **bulky** if:
- Its volume is ≥ 1,000,000 cm³, **OR**
- Any single dimension is ≥ 150 cm

### Heavy Package
A package is considered **heavy** if:
- Its mass is ≥ 20 kg

### Stack Assignment

| Condition | Stack | Description |
|-----------|-------|-------------|
| Not bulky AND Not heavy | **STANDARD** | Normal handling by automated systems |
| (Bulky OR Heavy) but NOT both | **SPECIAL** | Requires special handling (not automated) |
| Bulky AND Heavy | **REJECTED** | Cannot be processed (too dangerous) |

## Project Structure

```
├── sort_packages.py          # Main implementation
├── test_sort_packages.py     # Comprehensive unit tests
├── README.md                 # This file
```

## Installation & Usage

### Basic Usage

```python
from sort_packages import sort

# Categorize a package
result = sort(width=100, height=100, length=100, mass=10)
print(result)  # Output: SPECIAL (bulky by volume)
```

### Run Examples

```bash
python sort_packages.py
```

This will display example package categorizations.

### Run Tests

```bash
python -m unittest test_sort_packages.py -v
```

Or simply:

```bash
python test_sort_packages.py
```

## Test Coverage

The test suite includes **40+ test cases** organized into multiple test classes:

✅ **TestPackageSorting** - Core functionality tests
- STANDARD stack cases (small, light packages)
- SPECIAL stack cases (bulky and heavy packages)
- REJECTED stack cases (both bulky and heavy)
- Boundary condition tests
- Floating-point precision tests
- Zero and very small values

✅ **TestPackageSortingEdgeCases** - Boundary and edge case tests
- Equal dimensions
- Very thin but long packages
- Heavy but small packages
- Almost-rejected packages (near threshold boundaries)

✅ **TestInvalidInputs** - Input validation and error handling
- Missing arguments (width, height, length, mass)
- Non-numeric inputs (strings, lists, dictionaries)
- None values
- Type error handling

## Function Signature

```python
def sort(width: float, height: float, length: float, mass: float) -> str
```

**Parameters:**
- `width` (float): Width in centimeters
- `height` (float): Height in centimeters
- `length` (float): Length in centimeters
- `mass` (float): Mass in kilograms

**Returns:**
- `str`: One of `"STANDARD"`, `"SPECIAL"`, or `"REJECTED"`

## Example Test Cases

```python
# STANDARD - small and light
sort(50, 50, 50, 10)                    # → "STANDARD"
sort(149, 149, 149, 19)                 # → "STANDARD"

# SPECIAL - bulky
sort(200, 200, 500, 10)                 # → "SPECIAL" (volume: 20,000,000)
sort(150, 50, 50, 10)                   # → "SPECIAL" (dimension >= 150)

# SPECIAL - heavy
sort(50, 50, 50, 20)                    # → "SPECIAL" (mass >= 20)

# REJECTED - both bulky and heavy
sort(200, 200, 500, 25)                 # → "REJECTED"
sort(100, 100, 100, 20)                 # → "REJECTED"
```

## Key Implementation Details

1. **Volume Calculation**: Simple multiplication of three dimensions
2. **Bulky Check**: Combined condition using volume and dimension checks
3. **Heavy Check**: Simple mass threshold comparison
4. **Stack Assignment**: Decision logic handles all three output cases correctly

## Code Quality Features

- ✅ Clear, readable code with meaningful variable names
- ✅ Comprehensive docstring with examples
- ✅ Efficient logic without unnecessary computations
- ✅ Proper handling of floating-point numbers
- ✅ No external dependencies (pure Python)
- ✅ Extensive test coverage with edge cases
- ✅ Well-organized test classes for maintainability



## Running the Complete Test Suite

```bash
# Run all tests with verbose output
python -m unittest test_sort_packages.py -v

# Run specific test class
python -m unittest test_sort_packages.TestPackageSorting -v
python -m unittest test_sort_packages.TestPackageSortingEdgeCases -v
python -m unittest test_sort_packages.TestInvalidInputs -v

# Run specific test
python -m unittest test_sort_packages.TestInvalidInputs.test_missing_width -v

```


## Notes

- The implementation uses underscore in numbers (e.g., `1_000_000`) for readability
- Supports both integer and floating-point inputs
- Input validation is tested in the TestInvalidInputs class
- Missing arguments and non-numeric inputs raise TypeError (Python's built-in behavior)
- Negative values are expected to raise ValueError for real-world edge cases
- The function is pure with no side effects

---

*ParcelSentry - Automated Package Sorting System*
