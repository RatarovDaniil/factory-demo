import sqlite3

from ..generated import store
from ..generated.model import Board


def create(db: sqlite3.Connection, name: str) -> Board:
    """creates a board"""
    return store.insert(db, name=name.strip())
