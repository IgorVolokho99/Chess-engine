"""Search-tree nodes."""

from src.chess_core.position import Position


class Node:
    """A node holding a chess position in the search tree."""

    def __init__(self, position: Position) -> None:
        """Initialize a node for a position."""
        self.position = position
        self.children = []


