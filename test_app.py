from app import greet


def test_greet():
    result = greet()

    assert result == "Welcome to Python!"