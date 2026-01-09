import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark import Session
from snowflake.snowpark.functions import ai_complete
import json

st.title(":material/smart_toy: Hello, Cortex")

try:
    session = get_active_session()
except:
    conn = st.secrets["connections"]["snowflake"]
    session = Session.builder.configs(conn).create()

st.success("Successfully connected to Snowflake!")

model = "claude-3-7-sonnet"
prompt = st.text_input("Enter your prompt:")

if st.button("Generate Report"):
    st.write("Generating report...")
    st.write(f"Using model: {model}")
    st.write(f"Prompt: {prompt}")

    df = session.range(1).select(
        ai_complete(model=model, prompt=prompt).alias("response")
    )
    st.write("Query sent to Snowflake. Awaiting response...")
    col = df.collect()
    st.write(col)
    st.write(col[0])

    response_raw = col[0][0]
    response = json.loads(response_raw)
    st.write(response)

st.divider()
st.caption("Day 2: hello, Cortex! | 30 Days of AI")