"""
Lab 2 Task 2: Expression Type Checker
Implement type_check() for a simple expression language.
"""
from dataclasses import dataclass
from typing import Union, Any

# AST Node definitions
@dataclass
class IntLit:
    value: int

@dataclass
class FloatLit:
    value: float

@dataclass
class BoolLit:
    value: bool

@dataclass
class StringLit:
    value: str

@dataclass
class BinOp:
    op: str  # '+', '-', '*', '/', '==', '<', '>', 'and', 'or', '++'
    left: 'Expr'
    right: 'Expr'

@dataclass
class IfExpr:
    condition: 'Expr'
    then_branch: 'Expr'
    else_branch: 'Expr'

Expr = Union[IntLit, FloatLit, BoolLit, StringLit, BinOp, IfExpr]

# Type representations
class Type:
    pass

@dataclass
class IntType(Type):
    pass

@dataclass
class FloatType(Type):
    pass

@dataclass
class BoolType(Type):
    pass

@dataclass
class StringType(Type):
    pass

@dataclass
class TypeError_(Type):
    message: str


def type_check(expr: Expr) -> Type:
    """
    Determine the type of an expression.

    Type Rules:
    - IntLit -> IntType
    - FloatLit -> FloatType
    - BoolLit -> BoolType
    - StringLit -> StringType
    - Int + Int -> Int
    - Int + Float or Float + Int -> Float
    - Float + Float -> Float
    - Int / Int -> Float (division always produces float)
    - Bool and Bool -> Bool
    - Bool or Bool -> Bool
    - String ++ String -> String
    - Int == Int -> Bool (comparison produces bool)
    - IfExpr: condition must be Bool, branches must have same type

    Returns TypeError_ with message for invalid operations.
    """
    # YOUR CODE HERE
    
    # Handle literal expressions
    if isinstance(expr, IntLit):
        return IntType()
    elif isinstance(expr, FloatLit):
        return FloatType()
    elif isinstance(expr, BoolLit):
        return BoolType()
    elif isinstance(expr, StringLit):
        return StringType()
    
    # Handle binary operations
    elif isinstance(expr, BinOp):
        left_type = type_check(expr.left)
        right_type = type_check(expr.right)
        
        # Arithmetic operations
        if expr.op in ['+', '-', '*']:
            # Handle integer operations
            if isinstance(left_type, IntType) and isinstance(right_type, IntType):
                return IntType()
            # Handle mixed integer and float
            elif (isinstance(left_type, IntType) and isinstance(right_type, FloatType)) or \
                 (isinstance(left_type, FloatType) and isinstance(right_type, IntType)) or \
                 (isinstance(left_type, FloatType) and isinstance(right_type, FloatType)):
                return FloatType()
            else:
                raise TypeError(f"Invalid operands for {expr.op}: {left_type} and {right_type}")
        
        # Division always produces float
        elif expr.op == '/':
            if (isinstance(left_type, (IntType, FloatType)) and 
                isinstance(right_type, (IntType, FloatType))):
                return FloatType()
            else:
                raise TypeError(f"Invalid operands for /: {left_type} and {right_type}")
        
        # Boolean operations
        elif expr.op == 'and':
            if isinstance(left_type, BoolType) and isinstance(right_type, BoolType):
                return BoolType()
            else:
                raise TypeError(f"Invalid operands for 'and': {left_type} and {right_type}")
        
        elif expr.op == 'or':
            if isinstance(left_type, BoolType) and isinstance(right_type, BoolType):
                return BoolType()
            else:
                raise TypeError(f"Invalid operands for 'or': {left_type} and {right_type}")
        
        # String concatenation
        elif expr.op == '++':
            if isinstance(left_type, StringType) and isinstance(right_type, StringType):
                return StringType()
            else:
                raise TypeError(f"Invalid operands for ++: {left_type} and {right_type}")
        
        # Comparison operations
        elif expr.op == '==':
            # Check if both operands are integers
            if isinstance(left_type, IntType) and isinstance(right_type, IntType):
                return BoolType()
            else:
                raise TypeError(f"Invalid operands for ==: {left_type} and {right_type}")
        
        else:
            raise TypeError(f"Unknown operator: {expr.op}")
    
    # Handle if expressions
    elif isinstance(expr, IfExpr):
        # Check condition type
        cond_type = type_check(expr.cond)
        if not isinstance(cond_type, BoolType):
            raise TypeError(f"If condition must be Bool, got {cond_type}")
        
        # Check branch types
        then_type = type_check(expr.then_expr)
        else_type = type_check(expr.else_expr)
        
        # Check if branch types match
        if type(then_type) != type(else_type):
            raise TypeError(f"If branches must have same type, got {then_type} and {else_type}")
        
        return then_type
    
    else:
        raise TypeError(f"Unknown expression type: {type(expr)}")
    
    pass


def check_type_compatibility(expected_type: type, value: Any) -> bool:
    """
    Check if a runtime value is compatible with an expected Python type.

    This function performs runtime type compatibility checking, supporting:
    - Built-in types: int, float, str, bool, list, dict, set, tuple
    - NoneType and None values
    - Subtype relationships (e.g., bool is a subtype of int in Python)
    - Custom type hierarchies

    Args:
        expected_type: A Python type object (e.g., int, str, list, etc.)
        value: The runtime value to check for compatibility

    Returns:
        True if value is compatible with expected_type, False otherwise

    Examples:
        check_type_compatibility(int, 42) -> True
        check_type_compatibility(int, 42.5) -> False
        check_type_compatibility(list, [1, 2, 3]) -> True
        check_type_compatibility(str, "hello") -> True
        check_type_compatibility(type(None), None) -> True
        check_type_compatibility(int, True) -> True  # bool is subtype of int

    Notes:
        - Handle NoneType by checking against type(None)
        - Consider isinstance() for subtype checking
        - Handle special cases like bool being a subtype of int
    """
    # TODO: Implement type compatibility checking
    
    # Handle NoneType checking
    if expected_type is type(None):
        return value is None
    
    
    if expected_type is int and isinstance(value, bool):
        return False  
        return isinstance(value, expected_type)
    
    
    try:
        return isinstance(value, expected_type)
    except TypeError:
        
        return False

    raise NotImplementedError("check_type_compatibility not yet implemented")


def infer_type(value: Any) -> type:
    """
    Infer the Python type of a runtime value.

    This function analyzes a given value and returns its corresponding Python type.
    It should handle all basic Python types and support type inference for:
    - Numeric types: int, float, bool
    - String type: str
    - Collection types: list, dict, set, tuple
    - None type: NoneType

    Args:
        value: Any Python value

    Returns:
        The inferred type of the value as a Python type object

    Examples:
        infer_type(42) -> int
        infer_type(3.14) -> float
        infer_type("hello") -> str
        infer_type([1, 2, 3]) -> list
        infer_type({'a': 1}) -> dict
        infer_type(None) -> type(None)
        infer_type(True) -> bool

    Notes:
        - Use type() or isinstance() to determine the value's type
        - Consider the distinction between bool and int (even though bool is a subclass of int)
        - Preserve the exact type, not parent types
    """
    # TODO: Implement type inference
    return type(value)  


# Test expressions
if __name__ == "__main__":
    # Test: 1 + 2 -> Int
    e1 = BinOp('+', IntLit(1), IntLit(2))
    print(f"1 + 2: {type_check(e1)}")
    
    # Test: 1 + 2.0 -> Float
    e2 = BinOp('+', IntLit(1), FloatLit(2.0))
    print(f"1 + 2.0: {type_check(e2)}")
    
    # Test: "hello" ++ "world" -> String
    e3 = BinOp('++', StringLit("hello"), StringLit("world"))
    print(f'"hello" ++ "world": {type_check(e3)}')
    
    # Test: 1 + "hello" -> TypeError
    e4 = BinOp('+', IntLit(1), StringLit("hello"))
    print(f'1 + "hello": {type_check(e4)}')
