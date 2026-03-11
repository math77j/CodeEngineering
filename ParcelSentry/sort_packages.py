"""
Package Sorting System for Robotic Arm Dispatcher

This module implements a sorting function that categorizes packages based on
their physical dimensions and mass, determining which stack they should be
dispatched to in a robotic automation factory.
"""


def sort(width, height, length, mass):
    """
    Categorizes a package into one of three stacks based on volume and mass.
    
    Args:
        width (float): Width of the package in centimeters
        height (float): Height of the package in centimeters
        length (float): Length of the package in centimeters
        mass (float): Mass of the package in kilograms
        
    Returns:
        str: The stack name where the package should be dispatched:
            - 'STANDARD': Standard packages (not bulky and not heavy)
            - 'SPECIAL': Packages that are either bulky or heavy (but not both)
            - 'REJECTED': Packages that are both bulky and heavy
            
    Criteria:
        - Bulky: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
        - Heavy: mass >= 20 kg
    """
    # Type validation - check for bool FIRST (bool is subclass of int)
    for param_name, param_value in [('width', width), ('height', height),
                                     ('length', length), ('mass', mass)]:
        if isinstance(param_value, bool) or not isinstance(param_value, (int, float)):
            raise TypeError(
                f"Invalid {param_name}: expected number, "
                f"got {type(param_value).__name__}"
            )
    
    if width < 0 or height < 0 or length < 0 or mass < 0:
        raise ValueError(
            "Dimensions and mass must be non-negative"
        )
    
    # Calculate volume
    volume = width * height * length
    
    # Determine if package is bulky
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    
    # Determine if package is heavy
    is_heavy = mass >= 20
    
    # Determine stack based on criteria
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


if __name__ == "__main__":
    # Example usage
    print("Package Sorting System Examples:")
    print()
    
    # Standard package (small, light)
    print(f"100x100x100cm, 10kg: {sort(100, 100, 100, 10)}")
    
    # Bulky package (large volume)
    print(f"200x200x500cm, 10kg: {sort(200, 200, 500, 10)}")
    
    # Heavy package
    print(f"50x50x50cm, 25kg: {sort(50, 50, 50, 25)}")
    
    # Rejected package (both bulky and heavy)
    print(f"200x200x500cm, 25kg: {sort(200, 200, 500, 25)}")
    
    # Bulky due to one large dimension
    print(f"150x50x50cm, 10kg: {sort(150, 50, 50, 10)}")
