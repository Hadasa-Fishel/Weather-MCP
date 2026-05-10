import os
import sys
from dotenv import load_dotenv

load_dotenv()

os.environ["PYTHONUTF8"] = "1"
os.environ["PYTHONIOENCODING"] = "utf-8"
if sys.stdout is not None:
    sys.stdout.reconfigure(encoding='utf-8')
if sys.stderr is not None:
    sys.stderr.reconfigure(encoding='utf-8')

import netfree_unstrict_ssl
import httpx
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
original_async_init = httpx.AsyncClient.__init__
def new_async_init(self, *args, **kwargs):
    kwargs['verify'] = False
    original_async_init(self, *args, **kwargs)
httpx.AsyncClient.__init__ = new_async_init

import streamlit as st
import asyncio
from anthropic import Anthropic

from weather_Israel import (
    open_weather_forecast_israel,
    enter_weather_forecast_city_israel,
    select_weather_forecast_city_israel,
    extract_weather_page_content 
)

async def get_weather_data(city_name):
    """פונקציה שמאגדת את כל שלבי הרובוט (Playwright) ברצף"""
    await open_weather_forecast_israel()
    await enter_weather_forecast_city_israel(city_name)
    await select_weather_forecast_city_israel()
    await asyncio.sleep(2) 
    content = await extract_weather_page_content()
    return content

def summarize_weather_with_ai(raw_text, city):
    """שולח את הנתונים הגולמיים ל-Claude לקבלת סיכום"""
    
    my_api_key = os.getenv("ANTHROPIC_API_KEY")
    
    if not my_api_key:
        return "שגיאה: מפתח ה-API לא נמצא בקובץ ה-.env. אנא ודאי שהקובץ קיים ומכיל את המפתח."

    transport = httpx.HTTPTransport(verify=False)
    client = Anthropic(
        api_key=my_api_key, 
        http_client=httpx.Client(transport=transport)
    )
    
    prompt_text = f"""
    הנה טקסט גולמי שחולץ מאתר מזג אוויר:
    {raw_text[:2500]}
    
    אנא חלץ מתוכו את מזג האוויר והטמפרטורה המדויקת עבור העיר {city}.
    כתוב לי תשובה קצרה, יפה ואנושית בעברית, ללא אזכור של עוגיות, פרסומות או קוד.
    """
    
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=500,
        messages=[
            {"role": "user", "content": prompt_text}
        ]
    )
    
    return response.content[0].text


st.set_page_config(page_title="סוכן מזג האוויר", page_icon="🌤️", layout="centered")

st.markdown("""
<style>
    .stApp { background-color: #F0F8FF; }
    h1 { color: #004B87 !important; text-align: center; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    [data-testid="stChatMessage"]:nth-child(odd) { background-color: #FFFFFF; border: 1px solid #BFE0FF; border-radius: 15px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05); }
    [data-testid="stChatMessage"]:nth-child(even) { background-color: #E1F0FF; border-radius: 15px; }
    [data-testid="stChatInput"] { border-color: #80BFFF !important; }
</style>
""", unsafe_allow_html=True)

st.title("🌤️ סוכן מזג האוויר האישי")
st.markdown("<p style='text-align: center; color: #4A90E2;'>אני כאן כדי לבדוק עבורך את התחזית בכל עיר, ישירות מהדפדפן!</p>", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "שלום הדסה! 🌊 איזה מזג אוויר נבדוק היום?"}]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("הקלידי עיר (למשל: ירושלים, צפת)..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # טיפול בתשובת הבוט
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown(f"פותח דפדפן ושואב נתונים עבור **{prompt}**... ⏳")
        
        try:
            raw_data = asyncio.run(get_weather_data(prompt))
            
            message_placeholder.markdown("מנתח את הנתונים בעזרת בינה מלאכותית... 🧠")
            clean_answer = summarize_weather_with_ai(raw_data, prompt)
            
            message_placeholder.markdown(clean_answer)
            st.session_state.messages.append({"role": "assistant", "content": clean_answer})
            
        except Exception as e:
            error_msg = f"שגיאה בתהליך: {e}"
            message_placeholder.markdown(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})