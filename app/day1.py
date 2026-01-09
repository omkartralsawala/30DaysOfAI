import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark import Session

st.title(":material/vpn_key: Day1: Connect to Snowflake")

try:
    session = get_active_session()
except:
    st.write("No active Snowflake session found. Please configure your connection.")
    conn = st.secrets["connections"]["snowflake"]
    st.write(conn)
    session = Session.builder.configs(conn).create()


version = session.sql("SELECT CURRENT_VERSION()").collect()[0][0]
st.write("Version is ", version)


st.success(f"Successfully connected!: Snowflake Version: {version}")