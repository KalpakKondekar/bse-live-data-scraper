import json
import logging
from typing import Dict, List, Optional, Union

from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


TARGET_URL = (
    "https://www.bseindia.com/markets/equity/EQReports/"
    "mktwatchR.html?filter=gainer*all$all$"
)
TABLE_ROWS_SELECTOR = "table.table-striped.table-hover.table-bordered tbody tr"

logger = logging.getLogger(__name__)
ScrapedValue = Optional[Union[int, float, str]]
MarketRecord = Dict[str, ScrapedValue]


def _parse_number(value: str) -> ScrapedValue:
    value = value.strip().replace(",", "").replace("%", "").replace("\u2212", "-")
    if not value or value in {"-", "--"}:
        return None

    try:
        return float(value)
    except ValueError:
        return value


def scrape_bse_gainers(timeout: int = 20) -> List[MarketRecord]:
    """Fetch visible gainers from the BSE market-watch page."""
    options = webdriver.ChromeOptions()
    driver = None

    try:
        # Chrome is intentionally visible to make page behavior easier to debug.
        driver = webdriver.Chrome(options=options)
        driver.get(TARGET_URL)

        rows = WebDriverWait(driver, timeout).until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, TABLE_ROWS_SELECTOR)
            )
        )

        results = []
        for row_number, row in enumerate(rows, start=1):
            try:
                cells = row.find_elements(By.TAG_NAME, "td")
                security_code = cells[0].text.strip() if cells else ""
                if not security_code:
                    logger.warning(
                        "BSE market data row %d has no security code; skipping it.",
                        row_number,
                    )
                    continue

                name_cells = row.find_elements(By.CSS_SELECTOR, "td.td-text-left")
                numeric_cells = row.find_elements(
                    By.CSS_SELECTOR, "td.td-integer-right"
                )
                percentage_badges = row.find_elements(
                    By.CSS_SELECTOR, "td div.badge"
                )

                if not name_cells and not numeric_cells:
                    continue

                company_name = None
                if name_cells:
                    links = name_cells[0].find_elements(By.CSS_SELECTOR, "a")
                    company_name = (
                        links[0].text.strip() if links else name_cells[0].text.strip()
                    )
                    company_name = company_name or None

                ltp = _parse_number(numeric_cells[0].text) if numeric_cells else None
                if percentage_badges:
                    percentage_text = percentage_badges[-1].text
                elif len(numeric_cells) >= 3:
                    percentage_text = numeric_cells[-1].text
                else:
                    percentage_text = ""

                results.append(
                    {
                        "security_code": security_code,
                        "company_name": company_name,
                        "ltp": ltp,
                        "percentage_change": _parse_number(percentage_text),
                    }
                )
            except Exception:
                logger.warning(
                    "Could not extract BSE market data from table row %d; skipping it.",
                    row_number,
                    exc_info=True,
                )

        return results
    except TimeoutException as exc:
        raise RuntimeError(
            "Timed out waiting for BSE market-watch rows after "
            f"{timeout} seconds. Check the page and your internet connection."
        ) from exc
    except WebDriverException as exc:
        raise RuntimeError(
            "Could not start Chrome or load the BSE market-watch page. "
            f"Check that Chrome is installed and accessible. Details: {exc}"
        ) from exc
    finally:
        if driver is not None:
            driver.quit()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    print(json.dumps(scrape_bse_gainers(), indent=2))
