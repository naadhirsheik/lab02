"""
Lab 2 Task 1: Type Annotations
Add type hints to make mypy --strict pass with zero errors.
"""

# TODO: Add type hints to this class and all methods

from typing import List, Dict, Optional, Callable, TypeVar, Any

T = TypeVar('T')
U = TypeVar('U')

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add_item(self, name: str, price: float, quantity: int):
        self.items.append({"name": name, "price": price, "quantity": quantity})
    
    def remove_item(self, name: str):
        self.items = [item for item in self.items if item["name"] != name]
    
    def get_total(self) -> float:
        return sum(item["price"] * item["quantity"] for item in self.items)
    
    def apply_discount(self, percentage: float) -> float:
        total = self.get_total()
        return total * (1 - percentage / 100)


# TODO: Add type hints to these functions

def find_max(numbers: List[float]) -> Optional[float]:
    if not numbers:
        return None
    return max(numbers)


def merge_dicts(dict1: Dict[str, Any], dict2: Dict[str, Any]) -> Dict[str, Any]:
    result = dict1.copy()
    result.update(dict2)
    return result


def process_data(data: List[T], transformer: Callable[[T], U], filter_func: Callable[[T], bool]) -> List[U]:
    return [transformer(x) for x in data if filter_func(x)]
