import re
import streamlit as st

from parser import parse_input
from calculator import *

st.set_page_config(
    page_title="Smart AI Calculator",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Smart AI Calculator")

st.write("Type your question in natural language.")

st.info("""
Examples
        
. What is 25 + 40?
. Calculator 100 divided by 5
. Square root of 625
. 2 power 8
""")

query = st.text_input("Ask Anything")

if st.button("Calculator"):

    try:

        q = query.lower()

        if "square root" in q:

            number = float(re.findall(r"\d+\.?\d*", q)[0])

            answer = square_root(number)

        elif "percent" in q:

            nums = list(map(float, re.findall(r"\d+\.?\d*", q)))

            answer = percentage(nums[0], nums[1])

        elif "power" in q:

            nums = list(map(float, re.findall(r"\d+\.?\d*", q)))

        else:

            expression = parse_input(q)

            answer = evaluate(expression)

        st.success(f"Answer : {answer}")

    except Exception as e:

        st.error("I couldn't understand your question")
        st.write(e)                    