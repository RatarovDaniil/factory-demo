import sqlite3

from ..generated import store
from ..generated.model import Board


def get(db: sqlite3.Connection, id: int) -> Board:
    """returns the board or fails"""
    found = store.get(db, id)
    if found is None:
        raise LookupError(f"board {id} does not exist")
    return found
