
import streamlit as st
from assistant import generate_answer

st.set_page_config(
    page_title="ShopEase Customer Support",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ ShopEase Customer Support")
st.write("Welcome! Ask me questions about orders, returns, refunds, payments, and delivery.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Customer input
if prompt := st.chat_input("How can I help you today?"):
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Finding an answer..."):
            try:
                result = generate_answer(prompt)
                answer = result["answer"]
                usage = result["usage"]

                st.write(answer)

                st.caption(
                    f"Tokens — Input: {usage['input_tokens']} | "
                    f"Output: {usage['output_tokens']} | "
                    f"Total: {usage['total_tokens']}"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")
