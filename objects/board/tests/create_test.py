from objects import board


def test_create(db):
    assert board.create(db, "Team A").name == "Team A"
