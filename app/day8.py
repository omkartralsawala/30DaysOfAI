import streamlit as st

st.title(":material/chat: Meet the chat elements")

with st.chat_message("user"):
    st.write("Hello! Can you explain what Streamlit is?")

with st.chat_message("assistant"):
    st.write(
        "Sure! Streamlit is an open-source Python library that makes it easy to create and share custom web apps for machine learning and data science. "
        "With Streamlit, you can turn data scripts into interactive apps in minutes, without needing to know web development."
    )
    st.bar_chart([10, 20, 30, 40, 50])

prompt = st.chat_input("Type a message here...")
if prompt:
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        st.write(f"You just said: \n\n '{prompt}' \n\n(I don't have memory yet!)")

