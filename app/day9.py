import streamlit as st
from snowflake.snowpark import Session

st.title(":material/memory: Day 9 - Understanding Session State")

st.warning("**Instructions:** Try clicking the + and - buttons in both columns to see the difference")

col1, col2 = st.columns(2)

with col1:
    st.header(":material/cancel: Standard Variable")
    st.write("This resets on every click.")

    count_wrong = 0
    subcol_left, subcol_right = st.columns(2)

    with subcol_left:
        if st.button(":material/add:", key="std_plus"):
            count_wrong += 1
    
    with subcol_right:
        if st.button(":material/remove:", key="std_minus"):
            count_wrong -= 1
    
    st.metric("Standard Count", count_wrong)
    st.caption("It never gets past 1 or -1 because `count_wrong` reset to 0 before the math happens.")

with col2:
    st.header(":material/check_circle: Session state")
    st.write("This memeory presists.")

    if "counter" not in st.session_state:
        st.session_state.counter = 0
    
    subcol_left2, subcol_right2 = st.columns(2)

    with subcol_left2:
        if st.button(":material/add:", key="state_plus"):
            st.session_state.counter += 1

    with subcol_right2:
        if st.button(":material/remove:", key='state_minus'):
            st.session_state.counter -= 1

    st.metric("State count: ", st.session_state.counter)
    st.caption("This works because we only set the counter to 0 if it doesn't exist.")

st.divider()
st.caption("Day 9: Understanding Session state | 30 Days of AI")