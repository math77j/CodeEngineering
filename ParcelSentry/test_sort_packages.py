"""
Unit tests for the Package Sorting System.

Tests cover all three stack categories, edge cases, and boundary conditions.
"""

import unittest
from sort_packages import sort


class TestPackageSorting(unittest.TestCase):
    """Test cases for the package sorting function."""
    
    # STANDARD package tests
    def test_standard_small_light_package(self):
        """Small and light package should go to STANDARD."""
        self.assertEqual(sort(50, 50, 50, 10), "STANDARD")
    
    def test_standard_medium_package(self):
        """Medium package under limits should go to STANDARD."""
        self.assertEqual(sort(90, 90, 90, 15), "STANDARD")
    
    def test_standard_max_dimensions(self):
        """Package just under bulky dimension limit should go to STANDARD."""
        self.assertEqual(sort(95, 95, 95, 19), "STANDARD")
    
    def test_standard_large_volume_under_limit(self):
        """Package with large volume just under limit should go to STANDARD."""
        # Volume: 100 * 100 * 99 = 990,000 (under 1,000,000)
        self.assertEqual(sort(100, 100, 99, 19), "STANDARD")
    
    # SPECIAL - Bulky packages
    def test_special_bulky_by_volume(self):
        """Package with volume >= 1,000,000 should go to SPECIAL."""
        # Volume: 100 * 100 * 100 = 1,000,000
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
    
    def test_special_bulky_by_volume_large(self):
        """Package with large volume should go to SPECIAL."""
        # Volume: 200 * 200 * 500 = 20,000,000
        self.assertEqual(sort(200, 200, 500, 10), "SPECIAL")
    
    def test_special_bulky_by_width_dimension(self):
        """Package with width >= 150 should go to SPECIAL."""
        self.assertEqual(sort(150, 50, 50, 10), "SPECIAL")
    
    def test_special_bulky_by_height_dimension(self):
        """Package with height >= 150 should go to SPECIAL."""
        self.assertEqual(sort(50, 150, 50, 10), "SPECIAL")
    
    def test_special_bulky_by_length_dimension(self):
        """Package with length >= 150 should go to SPECIAL."""
        self.assertEqual(sort(50, 50, 150, 10), "SPECIAL")
    
    def test_special_bulky_by_large_dimension(self):
        """Package with one very large dimension should go to SPECIAL."""
        self.assertEqual(sort(10, 10, 200, 5), "SPECIAL")
    
    # SPECIAL - Heavy packages
    def test_special_heavy_package(self):
        """Package with mass >= 20 should go to SPECIAL."""
        self.assertEqual(sort(50, 50, 50, 20), "SPECIAL")
    
    def test_special_very_heavy_package(self):
        """Very heavy package should go to SPECIAL."""
        self.assertEqual(sort(50, 50, 50, 100), "SPECIAL")
    
    def test_special_heavy_boundary(self):
        """Package at heavy boundary should go to SPECIAL."""
        self.assertEqual(sort(50, 50, 50, 20.0), "SPECIAL")
    
    # REJECTED - Both bulky and heavy
    def test_rejected_both_bulky_and_heavy(self):
        """Package that is both bulky and heavy should be REJECTED."""
        # Bulky by volume: 200 * 200 * 500 = 20,000,000
        # Heavy: 25 kg
        self.assertEqual(sort(200, 200, 500, 25), "REJECTED")
    
    def test_rejected_bulky_dimension_and_heavy(self):
        """Package with large dimension and heavy mass should be REJECTED."""
        # Bulky by dimension: 150 cm
        # Heavy: 25 kg
        self.assertEqual(sort(150, 50, 50, 25), "REJECTED")
    
    def test_rejected_bulky_and_heavy_boundary(self):
        """Package at both boundaries should be REJECTED."""
        # Bulky: 100 * 100 * 100 = 1,000,000
        # Heavy: 20 kg
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
    
    def test_rejected_extremely_bulky_and_heavy(self):
        """Extremely bulky and heavy package should be REJECTED."""
        self.assertEqual(sort(500, 500, 500, 500), "REJECTED")
    
    # Edge cases with floating point numbers
    def test_floating_point_dimensions(self):
        """Should handle floating point dimensions."""
        self.assertEqual(sort(50.5, 50.5, 50.5, 15.5), "STANDARD")
    
    def test_floating_point_at_boundary(self):
        """Should handle floating point numbers at boundaries."""
        self.assertEqual(sort(99.9, 99.9, 99.9, 19.9), "STANDARD")
        self.assertEqual(sort(150.1, 50, 50, 10), "SPECIAL")
    
    # Volume boundary tests
    def test_volume_just_under_limit(self):
        """Volume just under limit should be STANDARD."""
        # Need three numbers that multiply to just under 1,000,000
        self.assertEqual(sort(99.9, 99.9, 99.9, 15), "STANDARD")
    
    def test_volume_at_boundary(self):
        """Volume at exactly 1,000,000 should be SPECIAL."""
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
    
    # Zero and very small values
    def test_very_small_package(self):
        """Very small package should go to STANDARD."""
        self.assertEqual(sort(1, 1, 1, 0.1), "STANDARD")
    
    def test_zero_mass(self):
        """Package with zero mass should still be categorized correctly."""
        self.assertEqual(sort(50, 50, 50, 0), "STANDARD")


class TestPackageSortingEdgeCases(unittest.TestCase):
    """Edge case tests for package sorting."""
    
    def test_equal_dimensions(self):
        """Package with equal dimensions."""
        # 100x100x100 = 1,000,000 (SPECIAL - bulky)
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
    
    def test_very_thin_but_long(self):
        """Very thin but long package (bulky by length)."""
        # 1 x 1 x 200 -> bulky by dimension
        self.assertEqual(sort(1, 1, 200, 5), "SPECIAL")
    
    def test_heavy_but_small(self):
        """Small but very heavy package."""
        self.assertEqual(sort(10, 10, 10, 50), "SPECIAL")
    
    def test_almost_rejected(self):
        """Package that is bulky but just under heavy threshold."""
        # Bulky by volume
        self.assertEqual(sort(100, 100, 100, 19.9), "SPECIAL")
    
    def test_almost_rejected_other_way(self):
        """Package that is heavy but just under bulky threshold."""
        # Heavy by mass, but not bulky
        self.assertEqual(sort(50, 50, 50, 20), "SPECIAL")


class TestInvalidInputs(unittest.TestCase):
    """Test cases for invalid inputs and error handling."""
    
    # Missing arguments tests
    def test_missing_width(self):
        """Should raise TypeError when width is missing."""
        with self.assertRaises(TypeError):
            sort(height=50, length=50, mass=10)
    
    def test_missing_height(self):
        """Should raise TypeError when height is missing."""
        with self.assertRaises(TypeError):
            sort(50, length=50, mass=10)
    
    def test_missing_length(self):
        """Should raise TypeError when length is missing."""
        with self.assertRaises(TypeError):
            sort(50, 50, mass=10)
    
    def test_missing_mass(self):
        """Should raise TypeError when mass is missing."""
        with self.assertRaises(TypeError):
            sort(50, 50, 50)
    
    def test_missing_all_arguments(self):
        """Should raise TypeError when no arguments provided."""
        with self.assertRaises(TypeError):
            sort()
    
    # Non-numeric input tests - should raise TypeError
    def test_non_numeric_width(self):
        """Should raise TypeError when width is not a number."""
        with self.assertRaises(TypeError):
            sort("100", 50, 50, 10)
    
    def test_non_numeric_height(self):
        """Should raise TypeError when height is not a number."""
        with self.assertRaises(TypeError):
            sort(50, "100", 50, 10)
    
    def test_non_numeric_length(self):
        """Should raise TypeError when length is not a number."""
        with self.assertRaises(TypeError):
            sort(50, 50, "100", 10)
    
    def test_non_numeric_mass(self):
        """Should raise TypeError when mass is not a number."""
        with self.assertRaises(TypeError):
            sort(50, 50, 50, "100")
    
    def test_none_width(self):
        """Should raise TypeError when width is None."""
        with self.assertRaises(TypeError):
            sort(None, 50, 50, 10)
    
    def test_none_height(self):
        """Should raise TypeError when height is None."""
        with self.assertRaises(TypeError):
            sort(50, None, 50, 10)
    
    def test_none_length(self):
        """Should raise TypeError when length is None."""
        with self.assertRaises(TypeError):
            sort(50, 50, None, 10)
    
    def test_none_mass(self):
        """Should raise TypeError when mass is None."""
        with self.assertRaises(TypeError):
            sort(50, 50, 50, None)
    
    def test_mixed_invalid_inputs(self):
        """Should raise TypeError with mixed invalid inputs."""
        with self.assertRaises(TypeError):
            sort("50", 50, None, "10")
    
    def test_list_as_dimension(self):
        """Should raise TypeError when dimension is a list."""
        with self.assertRaises(TypeError):
            sort([50, 50], 50, 50, 10)
    
    def test_dict_as_input(self):
        """Should raise TypeError when input is a dictionary."""
        with self.assertRaises(TypeError):
            sort({"width": 50}, 50, 50, 10)
    
    def test_bool_as_input(self):
        """Should raise TypeError when input is a boolean."""
        with self.assertRaises(TypeError):
            sort(True, 50, 50, 10)
    
    # Negative value tests - should raise ValueError
    def test_negative_width(self):
        """Should raise ValueError when width is negative."""
        with self.assertRaises(ValueError):
            sort(-50, 50, 50, 10)
    
    def test_negative_height(self):
        """Should raise ValueError when height is negative."""
        with self.assertRaises(ValueError):
            sort(50, -50, 50, 10)
    
    def test_negative_length(self):
        """Should raise ValueError when length is negative."""
        with self.assertRaises(ValueError):
            sort(50, 50, -50, 10)
    
    def test_negative_mass(self):
        """Should raise ValueError when mass is negative."""
        with self.assertRaises(ValueError):
            sort(50, 50, 50, -10)
    
    def test_multiple_negative_values(self):
        """Should raise ValueError when multiple parameters are negative."""
        with self.assertRaises(ValueError):
            sort(-50, -50, 50, 10)
    
    def test_all_negative_values(self):
        """Should raise ValueError when all parameters are negative."""
        with self.assertRaises(ValueError):
            sort(-50, -50, -50, -10)


if __name__ == "__main__":
    unittest.main()
