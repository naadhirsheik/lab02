"""
Task 3: Type Coercion Analysis

This module explores how different programming languages handle type coercion
(automatic type conversion) and documents the safety implications.

Type Coercion:
- Implicit conversion of one type to another
- Every language handles this differently
- Some coercions are safe, others are dangerous

This task requires documenting coercion examples and implementing safe handling.

Your Personalized Coercion Examples:
------------------------------------
You have been assigned specific coercion examples in Python, JavaScript, and C.
Document each one and classify it as safe or unsafe.

Example Classification:
- SAFE: No information loss, intuitive behavior
  - int to float: 5 -> 5.0
  - float to int: Explicit cast with understanding of data loss
  - str to int: Explicit conversion of valid numeric string

- UNSAFE: Information loss or unexpected behavior
  - float to int: Loss of decimal part
  - str to int: May fail on invalid input
  - Implicit widening in C: 8-bit to 16-bit (implementation dependent)
"""

from typing import Union, Any, List, Dict


# TODO: Create a data structure to document your coercion examples
# This could be a list of dicts or a custom class
# Each entry should contain:
# - language: str (Python, JavaScript, or C)
# - example: str (e.g., "int(\"123\")")
# - from_type: str (e.g., "str")
# - to_type: str (e.g., "int")
# - safe: bool (True if safe, False if unsafe)
# - explanation: str (why it's safe or unsafe)

COERCION_EXAMPLES: List[Dict[str, Any]] = [
    # TODO: Add your 9 personalized coercion examples here
    # 3 from Python, 3 from JavaScript, 3 from C
    # Example:
    # {
    #     "language": "Python",
    #     "example": "int(5.7)",
    #     "from_type": "float",
    #     "to_type": "int",
    #     "safe": False,
    #     "explanation": "Information loss: decimal part (.7) is truncated"
    # },

    
    # Python Examples
    {
        "language": "python",
        "example": "int('123')",
        "from_type": "str",
        "to_type": "int",
        "safe": True,
        "explanation": "Safe when string contains valid integer - explicit conversion with clear intent"
    },
    {
        "language": "python",
        "example": "5 + 3.14  # int + float",
        "from_type": "int",
        "to_type": "float",
        "safe": True,
        "explanation": "Safe implicit coercion - int promoted to float with no data loss"
    },
    {
        "language": "python",
        "example": "True + 5  # bool + int",
        "from_type": "bool",
        "to_type": "int",
        "safe": False,
        "explanation": "Unsafe - True coerces to 1, causing logical errors in boolean contexts"
    },
    
    # JavaScript Examples
    {
        "language": "javascript",
        "example": "'5' - 3",
        "from_type": "str",
        "to_type": "number",
        "safe": False,
        "explanation": "Unsafe - string '5' coerces to number, but behavior varies with non-numeric strings"
    },
    {
        "language": "javascript",
        "example": "5 + '5'",
        "from_type": "number",
        "to_type": "string",
        "safe": False,
        "explanation": "Unsafe - number coerces to string for concatenation, leading to '55' instead of 10"
    },
    {
        "language": "javascript",
        "example": "0 == false",
        "from_type": "boolean",
        "to_type": "number",
        "safe": False,
        "explanation": "Unsafe - loose equality coerces both sides to numbers, causing unexpected truthiness"
    },
    
    # C Examples
    {
        "language": "c",
        "example": "int x = 5; float y = x;  // implicit int to float",
        "from_type": "int",
        "to_type": "float",
        "safe": True,
        "explanation": "Safe - int to float conversion preserves value "
    },
    {
        "language": "c",
        "example": "int x = (int)3.14;  // explicit float to int",
        "from_type": "float",
        "to_type": "int",
        "safe": False,
        "explanation": "Unsafe - truncates decimal part, causing loss of precision"
    },
    {
        "language": "c",
        "example": "char c = 300;  // int to char (overflow)",
        "from_type": "int",
        "to_type": "char",
        "safe": False,
        "explanation": "Unsafe - integer overflow when value exceeds char range"
    }
]



def safe_add(a: Any, b: Any) -> Union[int, float, str]:
    """
    Safely add two values, handling type coercion carefully.

    This function demonstrates safe type handling by:
    1. Only allowing compatible types
    2. Raising TypeError for unsafe combinations
    3. Returning the appropriate result type

    Type Rules:
    - int + int = int
    - int + float = float (safe upcast)
    - float + float = float
    - str + str = str (concatenation)
    - int + str = TypeError (unsafe)
    - float + str = TypeError (unsafe)

    Args:
        a: First operand
        b: Second operand

    Returns:
        Result of addition with appropriate type

    Raises:
        TypeError: If the combination is unsafe
        TypeError: If types are not int, float, or str

    Example:
        safe_add(5, 3) -> 8
        safe_add(5, 3.5) -> 8.5
        safe_add("hello", " world") -> "hello world"
        safe_add(5, "hello") -> TypeError
    """
    # TODO: Implement safe addition with type checking
    # 1. Check types of a and b
    # 2. If both are int: return int result
    # 3. If one is float: return float result
    # 4. If both are str: return concatenated string
    # 5. Otherwise: raise TypeError with descriptive message

    # Get types of both operands
    type_a = type(a).__name__
    type_b = type(b).__name__
    
    # Check if both operands are allowed types (int, float, str)
    allowed_types = (int, float, str)
    
    if not isinstance(a, allowed_types) or not isinstance(b, allowed_types):
        raise TypeError(f"Unsupported type(s): {type_a} and/or {type_b}. Allowed types: int, float, str")
    
    # Case 1: Both are int
    if isinstance(a, int) and isinstance(b, int):
        return a + b
    
    # Case 2: One or both are float (safe numeric promotion)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        # Convert to float to ensure proper type
        return float(a) + float(b)
    
    # Case 3: Both are str (string concatenation)
    elif isinstance(a, str) and isinstance(b, str):
        return a + " " + b  # Add space between strings for readability
    
    # Case 4: Mixed numeric and string (unsafe)
    else:
        raise TypeError(f"Cannot safely add {type_a} and {type_b}. "
                       f"Numeric types can only be added to other numeric types, "
                       f"strings only to other strings.")


# Helper function to check if a coercion would be safe
def is_safe_addition(a: Any, b: Any) -> tuple[bool, str]:
    """
    Check if adding two values would be safe without actually performing the addition.
    
    Args:
    a: First operand
    b: Second operand
    
    Returns:
    Tuple of (is_safe: bool, reason: str)
    """
    allowed_types = (int, float, str)
    
    if not isinstance(a, allowed_types) or not isinstance(b, allowed_types):
        return False, f"Unsupported type(s): {type(a).__name__} and/or {type(b).__name__}"
    
    if isinstance(a, str) and isinstance(b, str):
        return True, "Both are strings - safe concatenation"
    
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return True, "Both are numeric types - safe numeric addition"
    
    # Mixed string and numeric
    if isinstance(a, str) or isinstance(b, str):
        return False, f"Cannot safely add {type(a).__name__} and {type(b).__name__} - would cause coercion"
    
    return False, "Unknown combination"
    pass


# TODO: Add any helper functions or additional analysis below
# For example, you might want to create functions to:
# - Check if a coercion is safe
# - Document implicit vs explicit coercions
# - Compare coercion behavior across languages
