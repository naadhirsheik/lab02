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
    """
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
                return TypeError_(f"Invalid operands for {expr.op}: {type(left_type).__name__} and {type(right_type).__name__}")
        
        # Division always produces float
        elif expr.op == '/':
            if (isinstance(left_type, (IntType, FloatType)) and 
                isinstance(right_type, (IntType, FloatType))):
                return FloatType()
            else:
                return TypeError_(f"Invalid operands for /: {type(left_type).__name__} and {type(right_type).__name__}")
        
        # Boolean operations
        elif expr.op == 'and' or expr.op == 'or':
            if isinstance(left_type, BoolType) and isinstance(right_type, BoolType):
                return BoolType()
            else:
                return TypeError_(f"Invalid operands for '{expr.op}': {type(left_type).__name__} and {type(right_type).__name__}")
        
        # String concatenation
        elif expr.op == '++':
            if isinstance(left_type, StringType) and isinstance(right_type, StringType):
                return StringType()
            else:
                return TypeError_(f"Invalid operands for ++: {type(left_type).__name__} and {type(right_type).__name__}")
        
        # Comparison operations
        elif expr.op in ['==', '<', '>']:
            # Check if both operands are integers
            if isinstance(left_type, IntType) and isinstance(right_type, IntType):
                return BoolType()
            else:
                return TypeError_(f"Invalid operands for {expr.op}: {type(left_type).__name__} and {type(right_type).__name__}")
        
        else:
            return TypeError_(f"Unknown operator: {expr.op}")
    
    # Handle if expressions
    elif isinstance(expr, IfExpr):
        # Check condition type
        cond_type = type_check(expr.condition)
        if not isinstance(cond_type, BoolType):
            return TypeError_(f"If condition must be Bool, got {type(cond_type).__name__}")
        
        # Check branch types
        then_type = type_check(expr.then_branch)
        else_type = type_check(expr.else_branch)
        
        # Check if branch types match
        if type(then_type) != type(else_type):
            return TypeError_(f"If branches must have same type, got {type(then_type).__name__} and {type(else_type).__name__}")
        
        return then_type
    
    else:
        return TypeError_(f"Unknown expression type: {type(expr).__name__}")


def check_type_compatibility(expected_type: type, value: Any) -> bool:
    """
    Check if a runtime value is compatible with an expected Python type.
    """
    # Handle NoneType checking
    if expected_type is type(None):
        return value is None
    
    # Special case: bool is a subtype of int in Python, but we want exact matching
    if expected_type is int and isinstance(value, bool):
        return False
    
    try:
        return isinstance(value, expected_type)
    except TypeError:
        return False


def infer_type(value: Any) -> type:
    """
    Infer the Python type of a runtime value.
    """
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
    
    # Test: if true then 1 else 2 -> Int
    e5 = IfExpr(BoolLit(True), IntLit(1), IntLit(2))
    print(f'if true then 1 else 2: {type_check(e5)}')
    
    # Test: if true then 1 else "hello" -> TypeError
    e6 = IfExpr(BoolLit(True), IntLit(1), StringLit("hello"))
    print(f'if true then 1 else "hello": {type_check(e6)}')
    
    # Test: 5 > 3 -> Bool
    e7 = BinOp('>', IntLit(5), IntLit(3))
    print(f'5 > 3: {type_check(e7)}')
