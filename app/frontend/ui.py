
import streamlit as st
import requests
import uuid

from app.config.settings import settings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

# Step 1: Configure Streamlit page
st.set_page_config(
    page_title="Multi AI Agent",
    layout="centered"
)

st.title("Multi AI Agent using Groq and Tavily")

# Step 2: Initialize conversation state
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

# Step 3: Configure AI agent
system_prompt = st.text_area(
    "Define your AI Agent:",
    height=70,
    value="You are a helpful AI assistant."
)

selected_model = st.selectbox(
    "Select your AI model:",
    settings.ALLOWED_MODEL_NAMES
)

allow_web_search = st.checkbox("Allow web search")

# Step 4: Display previous conversation
st.subheader("Conversation")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Step 5: Accept a new user query
user_query = st.chat_input("Enter your query...")

API_URL = "http://127.0.0.1:9999/chat"

if user_query:

    # Step 6: Add user message to conversation history
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    # Step 7: Prepare API payload
    payload = {
        "conversation_id": st.session_state.conversation_id,
        "model_name": selected_model,
        "system_prompt": system_prompt,
        "messages": st.session_state.messages,
        "allow_search": allow_web_search
    }

    try:

        logger.info("Sending request to backend")

        # Step 8: Send request to FastAPI
        response = requests.post(
            API_URL,
            json=payload,
            timeout=120
        )

        if not response.ok:
            try:
                backend_detail = response.json().get("detail", response.text)
            except requests.JSONDecodeError:
                backend_detail = response.text

            raise CustomException(
                f"Backend returned HTTP {response.status_code}",
                error_detail=backend_detail
            )

        # Step 9: Extract assistant response
        response_data = response.json()

        agent_response = response_data.get("response", "")

        # Step 10: Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": agent_response
        })

        logger.info("Successfully received response from backend")

        # Step 11: Display assistant response
        with st.chat_message("assistant"):
            st.markdown(agent_response)

    except Exception as e:

        # Remove the unanswered user message on failure
        st.session_state.messages.pop()

        logger.exception("Error while communicating with backend")

        st.error(
            str(
                CustomException(
                    "Failed to communicate with backend",
                    error_detail=e
                )
            )
        )
