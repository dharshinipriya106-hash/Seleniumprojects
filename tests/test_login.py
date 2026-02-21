import pytest
from pages.Login import login

def test_valid_login():
    """Test login with valid credentials."""
    assert login("admin", "password123") == True

def test_invalid_username():
    """Test login with an invalid username."""
    assert login("wronguser", "password123") == False

def test_invalid_password():
    """Test login with an invalid password."""
    assert login("admin", "wrongpass") == False

# Use parameterization to test multiple cases efficiently
@pytest.mark.parametrize("username, password, expected_result", [
    ("admin", "password123", True),
    ("wronguser", "password123", False),
    ("admin", "wrongpass", False),
    ("wronguser", "wrongpass", False),
])
def test_login_param(username, password, expected_result):
    """Test multiple login scenarios using parameterization."""
    assert login(username, password) == expected_result