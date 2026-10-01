import streamlit as st
from chatbot import get_response


st.set_page_config(
    page_title="Rabab AI",
    page_icon="🤖",
    layout="centered")


st.title("🤖 AI CHATBOT")
st.caption("Your personal AI assistant powered by Gemini")


# Create chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Store Gemini conversation ID
if "previous_id" not in st.session_state:
    st.session_state.previous_id = None


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# Chat input
prompt = st.chat_input("Ask me anything...")


if prompt:

    # Save and display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)


    try:

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                answer, interaction_id = get_response(prompt,st.session_state.previous_id)

                st.write(answer)


        # Save assistant reply
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


        # Save Gemini conversation state
        st.session_state.previous_id = interaction_id


    except Exception as e:

        st.error(f"Error: {e}")