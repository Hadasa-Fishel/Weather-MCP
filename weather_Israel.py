from mcp.server.fastmcp import FastMCP
from playwright.async_api import TimeoutError as PlaywrightTimeout
from playwright.async_api import async_playwright

mcp = FastMCP("weather-Israel")

FORECAST_URL = "https://www.weather2day.co.il/forecast"

browser_state = {
    "playwright": None,
    "browser": None,
    "page": None
}

@mcp.tool()
async def open_weather_forecast_israel() -> str:
    """פותח את הדפדפן ומנווט לדף מזג האוויר של ישראל."""
    if not browser_state["playwright"]:
        browser_state["playwright"] = await async_playwright().start()
        browser_state["browser"] = await browser_state["playwright"].chromium.launch(headless=False)
        browser_state["page"] = await browser_state["browser"].new_page()
    
    page = browser_state["page"]
    await page.goto(FORECAST_URL, wait_until="domcontentloaded", timeout=60000) 
    return f"Browser successfully opened and navigated to {FORECAST_URL}"

@mcp.tool()
async def enter_weather_forecast_city_israel(city: str) -> str:
    """מזין את שם העיר בשורת החיפוש באתר.
    
    Args:
        city: שם העיר בחיפוש (למשל: ירושלים, תל אביב)
    """
    page = browser_state.get("page")
    if not page:
        return "Error: Browser is not open. Call open_weather_forecast_israel first."
    
    search_input_selector = "#city_search_forecast"
    
    await page.wait_for_selector(search_input_selector)
    await page.fill(search_input_selector, city)
    
    await page.wait_for_timeout(1000) 
    return f"Successfully entered city: {city} into the search field."

@mcp.tool()
async def select_weather_forecast_city_israel() -> str:
    """בוחר את התוצאה הראשונה מתוך הרשימה הנפתחת של חיפוש הערים."""
    page = browser_state.get("page")
    if not page:
        return "Error: Browser is not open."
    
    dropdown_first_item_selector = "#city_search_forecastautocomplete-list > div:first-child"    
    try:
        await page.click(dropdown_first_item_selector)
        await page.wait_for_timeout(2000)
        return "Successfully selected the first city from the dropdown."
    except PlaywrightTimeout:
        return "Error: Could not find or click the dropdown list."

@mcp.tool()
async def extract_weather_page_content() -> str:
    """שולף את הטקסט מהדף הנוכחי (RAG Step) כדי לספק ל-LLM את הקונטקסט."""
    page = browser_state.get("page")
    if not page:
        return "Error: Browser is not open."
    
    text_content = await page.evaluate("document.body.innerText")
    
    cleaned_text = " ".join(text_content.split())
    return f"Weather Data Extracted:\n{cleaned_text[:4000]}"

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()