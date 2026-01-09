import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark import Session
from snowflake.snowpark.functions import ai_complete
import json

try:
    session = get_active_session()
except:
    conn = st.secrets["connections"]["snowflake"]
    session = Session.builder.configs(conn).create()

@st.cache_data
def call_cortex_llm(prompt_text):
    model = "claude-3-7-sonnet"
    df = session.range(1).select(
        ai_complete(model=model, prompt=prompt_text).alias("response")
    )
    response_raw = df.collect()[0][0]
    response_json = json.loads(response_raw)
    return response_json


st.title(":material/post: LinkedIn Post Generator v2")

content = st.text_input("Content URL:", "https://docs.snowflake.com/en/user-guide/views-semantic/overview")
tone = st.selectbox("Tone:", ["Professional", "Casual", "Funny"])
word_count = st.slider("Approximate word count:", 50, 300, 100)

if st.button("Generate Report"):
    with st.status("Starting engine...", expanded=True) as status:

        st.write(":material/psychology: Thinking : Analyzing constraints and tone ...")
        prompt = f"""
        You are an expert social media manager. Generate a LinkedIn post based on the following:

        Tone: {tone}
        Desired Length: Approximately {word_count} words
        Use content from this URL: {content}
        Generate only the LinkedIn post text. Use dash for bullet points.
        """

        st.write(":material/flash_on: Generating: contract Snowflake Corex...")
        response = call_cortex_llm(prompt)

        st.write(":material/check_circle: Post generation completed!")
        status.update(label="Post Generated Successfully!", state="complete")

    st.subheader("Generating Post:")
    st.markdown(response)