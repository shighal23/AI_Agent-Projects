import streamlit as st
from weather import get_weather

st.set_page_config(
    page_title="AI Weather Assistant",
    page_icon="🌦",
    layout="centered",
)

st.title("🌦 AI Weather Assistant")

st.write("Get live weather information for any city.")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    if city == "":
        st.warning("Please enter a city name.")

    else:

        weather = get_weather(city)

        if weather and "error" not in weather:
            st.success("Weather Found")

            st.subheader(f"{weather['city']}, {weather['country']}")

            st.write(f"🌡 Temperature : **{weather['temperature']} °C**")
            st.write(f"🥵 Feels Like : **{weather['feels_like']} °C**")
            st.write(f"💧 Humididty : **{weather['humidity']} %**")
            st.write(f"🌬 Wind Speed : **{weather['wind_speed']} m/s**")
            st.write(f"📈 Pressure : **{weather['pressure']} hPa**")
            st.write(f"☁ Weather : **{weather['description']}**")
        else:
            error_msg = weather.get("error") if isinstance(weather, dict) else "City not found or API error."
            st.error(error_msg)