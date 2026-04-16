"""Playwright-native Sync ElementUtils base class."""
import os
from datetime import datetime
from playwright.sync_api import Page

class ElementUtils:
    def __init__(self, page: Page):
        self.page = page

    def get_timestamp(self) -> str:
        return datetime.now().strftime("%Y%m%d_%H%M%S")

    def _get_locator(self, selector: str):
        """Unified discovery: tries Label, Placeholder, Role (Textbox/Button), and IDs."""
        if not selector:
            return self.page.locator("")
            
        # Clean up
        selector = selector.strip().strip("'").strip('"')
        
        # If it's already a complex selector (CSS/XPath), use it directly
        if any(c in selector for c in "#.[]>="):
            return self.page.locator(selector)
            
        # Smart Discovery Order: 
        # 1. Official Labels & Placeholders (Most stable)
        # 2. Semantic Roles (Textbox for typing, Button/Link for clicking)
        # 3. Direct IDs or Name attributes
        # 4. Generic Text (Last resort, as it might match non-interactive labels/paragraphs)
        return (
            self.page.get_by_label(selector, exact=False)
            .or_(self.page.get_by_placeholder(selector, exact=False))
            .or_(self.page.get_by_role("textbox", name=selector, exact=False))
            .or_(self.page.get_by_role("button", name=selector, exact=False))
            .or_(self.page.get_by_role("link", name=selector, exact=False))
            .or_(self.page.locator(f"#{selector}"))
            .or_(self.page.locator(f"[name='{selector}']"))
            .or_(self.page.get_by_text(selector, exact=False)) 
        )


    def navigate_to(self, url: str):
        self.page.goto(url, timeout=120000, wait_until="domcontentloaded")

    def click_element(self, *args):
        selector = args[1] if len(args) == 2 else args[0]
        self._get_locator(selector).first.click()

    def clear_and_send_keys(self, *args):
        if len(args) == 3:
            selector, text = args[1], args[2]
        else:
            selector, text = args[0], args[1]
        locator = self._get_locator(selector).first
        locator.clear()
        locator.fill(text)

    def get_element_text(self, selector: str) -> str:
        return self._get_locator(selector).first.inner_text()

    def get_elements(self, selector: str):
        return self._get_locator(selector).all()

    def is_element_displayed(self, *args) -> bool:
        selector = args[1] if len(args) == 2 else args[0]
        try:
            # Wait for at least one match to be visible
            self._get_locator(selector).first.wait_for(state="visible", timeout=15000)
            return True
        except:
            return False

    def is_element_visible(self, *args) -> bool:
        return self.is_element_displayed(*args)

    # Aliases for common AI hallucinations/variations
    def click_element_by_text(self, *args):
        self.click_element(*args)

    def click_by_text(self, *args):
        self.click_element(*args)

    def click(self, *args):
        self.click_element(*args)

    def enter_text(self, selector, text):
        self.clear_and_send_keys(selector, text)

    def take_screenshot(self, name: str = "screenshot"):
        results_dir = "test-results"
        if not os.path.exists(results_dir):
            os.makedirs(results_dir)
        filename = f"{name}_{self.get_timestamp()}.png"
        path = os.path.join(results_dir, filename)
        self.page.screenshot(path=path)
        print(f"Artifact saved: {path}")

    def capture_screenshot(self, name: str = "screenshot"):
        self.take_screenshot(name)

    def is_element_enabled(self, selector: str) -> bool:
        try:
            return self._get_locator(selector).first.is_enabled(timeout=5000)
        except:
            return False

    def get_current_url(self) -> str:
        return self.page.url

