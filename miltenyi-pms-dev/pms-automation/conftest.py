import os
import pytest
from config.settings import USERS, BASE_URL
from pages.login_page import LoginPage

# Optional viewing pause in milliseconds. 0 = no pause (normal runs).
WATCH_MS = int(os.environ.get("WATCH_MS", "0"))


def _logged_in_check(page):
    page.get_by_role("link", name="Dashboard").wait_for()
    if WATCH_MS:
        page.wait_for_timeout(WATCH_MS)   # only to let a human look

@pytest.fixture(scope="session")
def auth_state(browser, tmp_path_factory):
    folder = tmp_path_factory.mktemp("auth")
    paths = {}
    for role, (email, pw) in USERS.items():
        ctx = browser.new_context(base_url=BASE_URL)
        page = ctx.new_page()
        LoginPage(page).open().login(email, pw)
        _logged_in_check(page)
        paths[role] = str(folder / f"{role}.json")
        ctx.storage_state(path=paths[role])
        ctx.close()
    return paths


def _logged_in(role):
    @pytest.fixture
    def fixture(browser, auth_state):
        ctx = browser.new_context(base_url=BASE_URL, storage_state=auth_state[role])
        page = ctx.new_page()
        yield page
        if WATCH_MS:
            page.wait_for_timeout(WATCH_MS)
        ctx.close()
    return fixture


admin_page = _logged_in("admin")
mentor_page = _logged_in("mentor")
mentor2_page = _logged_in("mentor2")
staff_page = _logged_in("staff")