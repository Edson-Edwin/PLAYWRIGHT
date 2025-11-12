# conftest.py
import pytest
from pathlib import Path
from datetime import datetime

DEBUG_DIR = Path("debug_outputs")
DEBUG_DIR.mkdir(exist_ok=True)

def _safe_name(item, when):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    base = f"{item.name}_{when}_{ts}"
    return "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in base)[:180]

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture screenshot, HTML snippet and (if present) the login error banner text
    for failures in setup/call/teardown and attach to pytest-html report.
    """
    outcome = yield
    rep = outcome.get_result()

    if rep.when not in ("setup", "call", "teardown"):
        return

    if not rep.failed:
        return

    page = item.funcargs.get("page")
    if not page:
        # nothing to attach if no Playwright page fixture
        return

    name = _safe_name(item, rep.when)
    png = DEBUG_DIR / f"{name}.png"
    html_file = DEBUG_DIR / f"{name}.html"
    banner_txt_file = DEBUG_DIR / f"{name}_banner.txt"

    # take screenshot
    try:
        page.screenshot(path=str(png), full_page=True)
        print(f"\n[conftest] screenshot saved: {png}")
    except Exception as e:
        print("[conftest] screenshot failed:", e)
        png = None

    # save page HTML snippet (first 50k chars)
    try:
        content = page.content()
        html_file.write_text(content[:50000], encoding="utf-8")
        print(f"[conftest] html saved: {html_file}")
    except Exception as e:
        print("[conftest] save html failed:", e)
        html_file = None

    # try to capture any visible error banner text (common on saucedemo)
    try:
        banners = page.locator("h3[data-test='error']")
        if banners.count() > 0:
            txt = banners.nth(0).inner_text()
            banner_txt_file.write_text(txt, encoding="utf-8")
            print(f"[conftest] banner text saved: {banner_txt_file}")
        else:
            # try generic text in page
            body_text = page.locator("body").inner_text()[:1000]
            banner_txt_file.write_text(body_text, encoding="utf-8")
    except Exception as e:
        print("[conftest] capture banner failed:", e)
        banner_txt_file = None

    # attach to pytest-html report if available
    try:
        extra = getattr(rep, "extra", None)
        if extra is not None:
            from pytest_html import extras
            if png:
                rep.extra.append(extras.png(str(png)))
            if html_file:
                rep.extra.append(extras.text(html_file.read_text(encoding="utf-8"), name=f"{name}.html"))
            if banner_txt_file:
                rep.extra.append(extras.text(banner_txt_file.read_text(encoding="utf-8"), name=f"{name}_page_text.txt"))
    except Exception as e:
        print("[conftest] attach to html failed:", e)

@pytest.fixture(autouse=True)
def ensure_debug_dir():
    DEBUG_DIR.mkdir(exist_ok=True)
    yield
