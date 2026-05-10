# 🌤️ Israel Weather MCP Server

שרת MCP (Model Context Protocol) חכם המאפשר למודלי שפה (LLMs) לברר את תחזית מזג האוויר המדויקת בישראל בזמן אמת, באמצעות שליטה אוטומטית בדפדפן.

הפרויקט עוקף את הצורך ב-API חיצוני של מזג אוויר, ובמקום זאת מדגים יכולות אוטומציה מתקדמות (RPA) על ידי פתיחת דפדפן, ניווט עצמאי לאתר "Weather2Day", בחירת עיר, ושאיבת הנתונים להמשך עיבוד על ידי בינה מלאכותית.

## ✨ תכונות מרכזיות

* **שליטה בדפדפן ללא מגע יד אדם:** אוטומציה מלאה באמצעות `Playwright`.
* **כלי MCP מובנים:** השרת חושף 3 כלים ייעודיים ל-LLM (פתיחת אתר, חיפוש עיר, חילוץ תוכן).
* **AI Analysis:** חיבור ל-Gemini 2.5 Flash לניתוח וסיכום הטקסט הגולמי מהאתר.
* **ממשק משתמש אלגנטי:** כולל ממשק צ'אט נקי, מינימליסטי ורספונסיבי הבנוי ב-`Streamlit`.

## 🛠️ טכנולוגיות (Tech Stack)

* **שפת פיתוח:** Python 3.10+
* **אוטומציה:** Playwright
* **תשתית MCP:** FastMCP (Anthropic SDK)
* **בינה מלאכותית:** Google Gemini API
* **ממשק משתמש:** Streamlit
* **ניהול חבילות:** `uv`

## 🚀 התקנה והרצה

1. **שיבוט המאגר (Clone):**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
   cd YOUR_REPO_NAME

התקנת תלויות ודפדפן:

Bash
uv sync
uv run playwright install chromium
הגדרת משתני סביבה:
צרו קובץ .env בתיקיית השורש של הפרויקט והוסיפו את מפתח ה-API שלכם:

קטע קוד
GEMINI_API_KEY=your_api_key_here
💻 אופן השימוש
הפרויקט כולל שתי דרכים להרצה:

אופציה א': ממשק משתמש גרפי (מומלץ)
ממשק צ'אט נקי ונוח הבנוי ב-Streamlit:

Bash
uv run streamlit run ui_app.py
אופציה ב': הרצה דרך המסוף (Terminal)
ממשק טקסטואלי לצורך בדיקות או שימוש ללא ממשק גרפי:

Bash
uv run host.py
🧩 מבנה הפרויקט
weather_Israel.py - ליבת השרת (MCP Server) ופונקציות האוטומציה של Playwright.

host.py - קובץ הלקוח (Client) המקשר בין השרת לבין ה-API של ג'מיני.

ui_app.py - אפליקציית ה-Streamlit המספקת את ממשק המשתמש (UI).

.env - קובץ משתני הסביבה (אינו עולה לגיטהאב מטעמי אבטחה).