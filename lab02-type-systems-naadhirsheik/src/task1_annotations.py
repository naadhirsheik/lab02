"""
Lab 2 Task 1: Type Annotations
Add type hints to make mypy --strict pass with zero errors.
"""

# TODO: Add type hints to this class and all methods
from typing import List, Dict, Optional, Callable, TypeVar, Any, Union
from typing import TypedDict

T = TypeVar('T')
U = TypeVar('U')

class CartItem(TypedDict):
    """Type definition for shopping cart items."""
    name: str
    price: float
    quantity: int

class ShoppingCart:
    """A simple shopping cart implementation."""
    
    def __init__(self) -> None:
        """Initialize an empty shopping cart."""
        self.items: List[CartItem] = []
    
    def add_item(self, name: str, price: float, quantity: int) -> None:
        """
        Add an item to the cart.
        
        Args:
            name: Item name
            price: Item price
            quantity: Number of items
        """
        self.items.append({"name": name, "price": price, "quantity": quantity})
    
    def remove_item(self, name: str) -> None:
        """
        Remove all items with the given name from the cart.
        
        Args:
            name: Name of items to remove
        """
        self.items = [item for item in self.items if item["name"] != name]
    
    def get_total(self) -> float:
        """
        Calculate the total price of all items in the cart.
        
        Returns:
            Total price as float
        """
        return sum(item["price"] * item["quantity"] for item in self.items)
    
    def apply_discount(self, percentage: float) -> float:
        """
        Apply a percentage discount to the total.
        
        Args:
            percentage: Discount percentage (0-100)
        
        Returns:
            Discounted total
        """
        total = self.get_total()
        return total * (1 - percentage / 100)


def find_max(numbers: List[float]) -> Optional[float]:
    """
    Find the maximum value in a list of numbers.
    
    Args:
        numbers: List of float values
    
    Returns:
        Maximum value or None if the list is empty
    """
    if not numbers:
        return None
    return max(numbers)


def merge_dicts(dict1: Dict[str, Any], dict2: Dict[str, Any]) -> Dict[str, Any]:
    """
    Merge two dictionaries, with dict2 taking precedence.
    
    Args:
        dict1: First dictionary
        dict2: Second dictionary
    
    Returns:
        Merged dictionary
    """
    result = dict1.copy()
    result.update(dict2)
    return result


def process_data(data: List[T], 
                 transformer: Callable[[T], U], 
                 filter_func: Callable[[T], bool]) -> List[U]:
    """
    Process a list by filtering and transforming elements.
    
    Args:
        data: Input list
        transformer: Function to transform elements
        filter_func: Function to filter elements
    
    Returns:
        List of transformed elements that passed the filter
    """
    return [transformer(x) for x in data if filter_func(x)]

