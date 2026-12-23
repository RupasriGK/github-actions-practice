from app import greet


def test_greet():
    result = greet()

    assert result == "Hello from GitHub Actions!"