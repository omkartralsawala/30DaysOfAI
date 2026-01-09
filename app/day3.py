import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark import Session
from snowflake.cortex import Complete
import time

st.title(":material/airwave: Day3: Write Streams")

try:
    session = get_active_session()
except:
    conn = st.secrets['connections']['snowflake']
    session = Session.builder.configs(conn).create()

llm_models = ["claude-3-7-sonnet", "mistral-large", "llama3.1-8b"]
model = st.selectbox("Select LLM Model", llm_models)

prompt = st.text_area("Enter your prompt:", "What is python ?", height=150)
streaming_method = st.radio(
    "Streaming Methods:", 
    ["Direct (stream = True)", "Custom Generator"], 
    help="Choose how to stream the response.."
)

def custom_stream_generator():
    output = Complete(session=session, model=model, prompt=prompt)

    for chunk in output:
        yield chunk
        time.sleep(0.10)

if st.button("Generate Response"):
    if streaming_method == "Direct (stream = True)":
        with st.spinner(f"Generating response with {model}..."):
            stream_generator = Complete(session=session, model=model, prompt=prompt, stream=True)
            st.write_stream(stream_generator)
    else:
        with st.spinner(f"Generating response with {model}..."):
            st.write_stream(custom_stream_generator)

st.divider()
st.caption("Day 3: Write streams | 30 Days of AI")