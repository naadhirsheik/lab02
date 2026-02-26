"""
Task 4: Static vs Dynamic Type Systems - Trade-offs

This module explores the trade-offs between dynamic typing (duck typing) and
static typing (generics) by implementing a PriorityQueue twice.

The fundamental question:
When should you use duck typing vs static generics?

Duck Typing (Dynamic):
- "If it walks like a duck and quacks like a duck, it's a duck"
- No explicit interface requirements
- Maximum flexibility, but less compiler support
- Runtime errors only

Static Generics (Static):
- Explicit type bounds and constraints
- Compile-time checking (via mypy)
- Better IDE support and documentation
- Safer but less flexible

Your Assignment:
1. Implement DuckTypedPriorityQueue using dynamic typing
2. Implement GenericPriorityQueue using TypeVar and Generic
3. Analyze the trade-offs in the module docstring (200+ words)
"""

from typing import Any, Generic, TypeVar, List, Optional, Protocol
from abc import ABC, abstractmethod
import heapq


class Comparable(Protocol):
    """
    Protocol defining what makes something 'comparable'.

    This is structural typing: any object with __lt__ is Comparable.
    """

    def __lt__(self, other: Any) -> bool:
        """Less-than comparison."""
        ...


T = TypeVar("T", bound=Comparable)


class DuckTypedPriorityQueue:
    """
    Priority queue using duck typing (no type restrictions).

    This queue accepts any items that support comparison operations.
    No explicit type checking - if it can be compared, it works.

    Advantages:
    - Maximum flexibility
    - No type declaration needed
    - Can mix different comparable types

    Disadvantages:
    - Runtime errors if items aren't comparable
    - IDE doesn't know what type to expect
    - Harder to document requirements
    """

    def __init__(self) -> None:
        """Initialize an empty priority queue using a list as a heap."""
        # TODO: Initialize heap storage
        self._heap: List[Any] = []

    def push(self, item: Any) -> None:
        """
        Add an item to the priority queue.

        Args:
            item: Any item that supports comparison (has __lt__ method)

        Raises:
            TypeError: At runtime, only if item doesn't support comparison
        """
        # TODO: Add item to heap
        # Hint: Use heapq.heappush()
        heapq.heappush(self._heap, item)
        pass

    def pop(self) -> Any:
        """
        Remove and return the smallest item.

        Returns:
            The smallest item in the queue

        Raises:
            IndexError: If the queue is empty
        """
        # TODO: Remove and return minimum item
        # Hint: Use heapq.heappop()
        if self.is_empty():
            raise IndexError("Cannot pop from an empty priority queue")
        return heapq.heappop(self._heap)
        pass

    def is_empty(self) -> bool:
        """
        Check if the queue is empty.

        Returns:
            True if the queue has no items, False otherwise
        """
        # TODO: Check if heap is empty
        return len(self._heap) == 0
        pass


class GenericPriorityQueue(Generic[T]):
    """
    Priority queue using static generics (type-safe).

    This queue is parameterized by type T, which must be comparable.
    Type checkers like mypy can verify correctness at development time.

    Advantages:
    - Type safety (mypy catches mistakes)
    - Better IDE support and autocomplete
    - Clear documentation of what types work
    - Self-documenting code

    Disadvantages:
    - More verbose declaration
    - Type bounds can be restrictive
    - Requires mypy setup
    """

    def __init__(self) -> None:
        """Initialize an empty generic priority queue."""
        # TODO: Initialize heap storage
        self._heap: List[T] = []
        pass

    def push(self, item: T) -> None:
        """
        Add an item to the priority queue.

        Args:
            item: An item of type T (must be comparable)

        Note:
            Type checkers verify that item is of type T at development time.
        """
        # TODO: Add item to heap
        # Hint: Use heapq.heappush()
        heapq.heappush(self._heap, item)
        pass

    def pop(self) -> T:
        """
        Remove and return the smallest item.

        Returns:
            The smallest item of type T

        Raises:
            IndexError: If the queue is empty
        """
        # TODO: Remove and return minimum item
        if self.is_empty():
            raise IndexError("Cannot pop from an empty priority queue")
        return heapq.heappop(self._heap)
        pass

    def is_empty(self) -> bool:
        """
        Check if the queue is empty.

        Returns:
            True if the queue has no items, False otherwise
        """
        # TODO: Check if heap is empty
        return len(self._heap) == 0
        pass


def compare_approaches() -> str:
    """
    Analyze and document the trade-offs between duck typing and generics.

    This function should return a comprehensive analysis (200+ words) covering:

    1. Type Safety:
       - How do duck typing and generics differ in catching type errors?
       - When are errors detected (compile vs runtime)?

    2. Flexibility:
       - Which approach is more flexible?
       - How do they handle heterogeneous data?

    3. IDE Support:
       - How does each approach affect IDE features?
       - Code completion, jump-to-definition, refactoring?

    4. Runtime Performance:
       - Does static typing have runtime overhead?
       - Any performance differences in execution?

    5. Maintainability:
       - Which is easier to maintain long-term?
       - How do they scale to large codebases?

    Returns:
        A multi-paragraph analysis of the trade-offs
    """
    # TODO: Write a comprehensive analysis
    # This should be 200+ words covering the points above
    # You can use this template as a starting point:


    analysis = """
    Duck typing and generics represent two fundamentally different approaches to type handling, each with distinct trade-offs that impact software development.

    Type Safety represents perhaps the most significant distinction. Duck typing, exemplified by languages like Python, defers type checking until runtime—if an object walks like a duck and quacks like a duck, it is treated as a duck. This means type errors only surface during execution, potentially causing late-stage failures. Generics, found in languages like Java or TypeScript, enable compile-time type checking, catching type mismatches early in development. This early error detection can significantly reduce debugging time and prevent production issues.

    Flexibility showcases duck typing's greatest strength. By focusing on behavior rather than explicit type declarations, duck typing allows for remarkable adaptability—any object implementing the required methods can be used interchangeably. This makes handling heterogeneous data seamless, as collections can contain diverse types as long as they support the necessary operations. Generics, while offering type safety, impose stricter contracts that can feel constraining, though modern languages increasingly support union types and type narrowing to increase flexibility.

    IDE Support heavily favors generics. Static type information enables powerful features like intelligent code completion, accurate jump-to-definition navigation, and safe refactoring tools. IDEs can provide real-time feedback about type mismatches and suggest appropriate methods based on known types. Duck typing limits IDE capabilities to inference and heuristics, often resulting in less precise suggestions and making large-scale refactoring riskier.

    Runtime Performance differs surprisingly little in practice. Generic type information is typically erased during compilation (as in Java) or used only for type checking without runtime overhead. The performance characteristics of the code depend more on implementation details than the typing approach itself. However, statically-typed languages often enable compiler optimizations that dynamically-typed languages cannot safely apply.

    Maintainability presents a nuanced trade-off. Generics excel in large codebases by making interfaces explicit and self-documenting—developers can understand what types a function expects without examining its implementation. This self-documenting nature becomes invaluable as teams grow and codebases age. Duck typing offers faster prototyping and less verbosity, but can become cryptic over time as implicit expectations become buried in documentation or tests. Large duck-typed codebases often require extensive testing to compensate for the lack of compile-time guarantees, while generics provide a formal contract that tools can verify automatically.

    The choice between these approaches ultimately depends on context: duck typing enables rapid development and flexibility, while generics provide safety and tooling benefits that become increasingly valuable as systems grow in complexity.
    """
    
    return analysis.strip()



# TODO: Add example usage demonstrating both approaches

def demo() -> None:
    
    # Example usage of DuckTypedPriorityQueue
    duck_queue = DuckTypedPriorityQueue()
    duck_queue.push(5)
    duck_queue.push(2)
    duck_queue.push(8)
    print("DuckTypedPriorityQueue:")
    while not duck_queue.is_empty():
        print(duck_queue.pop())

    # Example usage of GenericPriorityQueue
    generic_queue = GenericPriorityQueue[int]()
    generic_queue.push(5)
    generic_queue.push(2)
    generic_queue.push(8)
    print("\nGenericPriorityQueue:")
    while not generic_queue.is_empty():
        print(generic_queue.pop())

if __name__ == "__main__":
    print(compare_approaches())
    demo()