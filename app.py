import os
import streamlit as st
import groq
from groq import Groq
from config import GROQ_API_KEY
from prompts import SYSTEM_PROMPT
from calculator import * 

st.set_page_config(
    page_title="🤖 AI Calculator",
    page_icon= "🧮",
    layout="wide"
)

client = Groq(api_key=GROQ_API_KEY)

st.sidebar.title("🧮 AI Calculator")

# Make the Groq model editable from the sidebar so users can switch
# away from decommissioned models without editing source code.
model_default = os.getenv("GROQ_MODEL", "llama3-8b-8192")
model_input = st.sidebar.text_input("Groq model", value=model_default)
st.sidebar.caption("If a model is decommissioned, replace it here with a supported model name.")

menu = st.sidebar.radio(
    "Select Option",
    [
        "AI Chat",
        "Basic Calculator",
        "Scientific Calculator",
        "Expression Solver"
    ]
)

st.title("🤖 AI Calculator")

if menu == "AI Chat":

    st.subheader("Ask anything about Mathematics")

    question = st.text_area("Ask your question")

    if st.button("Ask AI"):

        if question != "":
            try:
                response = client.chat.completions.create(
                    model=model_input,
                    messages=[
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT
                        },
                        {
                            "role": "user",
                            "content": question
                        }
                    ]
                )

                answer = response.choices[0].message.content
                st.success(answer)

            except groq.GroqError as err:
                err_text = str(err)
                if 'model_decommissioned' in err_text or 'decommissioned' in err_text:
                    st.error(
                        "The selected model has been decommissioned. "
                        "Change the model name in the sidebar (Groq model) to a supported model. "
                        "See https://console.groq.com/docs/deprecations for guidance."
                    )
                else:
                    st.error(f"Groq API error: {err}")
            except Exception as err:
                st.error(f"Unexpected error: {err}")

elif menu == "Basic Calculator":

    st.subheader("Basic Calculator")

    operation = st.selectbox(
        "Operation",
        [
            "Addition",
            "Subtraction",
            "Multiplication",
            "Division",
            "Power",
            "Percentage"
        ]
    )

    a = st.number_input("First Number", value=0.0)

    b = st.number_input("Second Number", value=0.0)

    if st.button("Calculator"):

        if operation == "Addition":
            result = add(a, b)

        elif operation == "Subtraction":
            result = subtract(a, b)

        elif operation == "Multiplication":
            result = multiply(a, b)

        elif operation == "Division":
            result = divide(a,b)

        elif operation == "Power":
            result = power(a, b)

        elif operation == "Percentage":
            result = percentage(a, b)

        st.success(f"Result : {result}")

elif menu == "Scientific Calculator":

    st.subheader("Scientific Calculator")

    operation = st.selectbox(
        "Select",
        [
            "Square Root",
            "Factorial",
            "Log",
            "Sin",
            "Cos",
            "Tan"
        ]
    )  

    number = st.number_input("Enter Number", value=0.0)

    if st.button("Calculate"):

        if operation == "Square Root":
            result = square_root(number)

        elif operation == "Factorial":
            result = factorial(number)

        elif operation == "Log":
            result = logarithm(number)

        elif operation == "Sin":
            result = sine(number)

        elif operation == "Cos":
            result = cosine(number)

        elif operation == "Tan":
            result = tangent(number)

        st.success(result)

elif menu == "Expression Solver":

    st.subheader("Expression Solver")

    expression = st.text_input(
        "Example : 2+5*6 or sqrt(25)"
    )    

    if st.button("Solve"):

        try:

            result = solve_expression(expression)

            st.success(result)

        except Exception as e:

            st.error("Invalid Expression")                                                    

