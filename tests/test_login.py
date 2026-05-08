import pytest

from pages.login_page import LoginPage


@pytest.mark.parametrize(
    "username,password,expected",
    [
        ("standard_user", "secret_sauce", True),
        ("wrong_user", "wrong_pass", False),
        ("locked_out_user", "secret_sauce", False)
    ]
)

def test_login(page, username, password, expected):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(username, password)

    if expected:
        assert "inventory" in page.url
    else:
        assert "Epic sadface" in login_page.get_error_message()