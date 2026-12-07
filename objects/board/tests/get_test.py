import pytest

from objects import board


def test_get(db):
    assert board.get(db, board.create(db, "Team A").id).name == "Team A"


def test_get_missing(db):
    with pytest.raises(LookupError):
        board.get(db, 999)
