from fastapi import FastAPI, HTTPException

from app.schemas.request_schema import RequestState
from app.core.ai_agent import get_response_from_ai_agents
from app.config.settings import settings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

app = FastAPI(title="MULTI AI AGENT")


@app.post("/chat")
def chat_endpoint(request: RequestState):

    logger.info(
        f"Received request for model: {request.model_name}"
    )

    # Step 1: Validate the requested model
    if request.model_name not in settings.ALLOWED_MODEL_NAMES:

        logger.warning("Invalid model name")

        raise HTTPException(
            status_code=400,
            detail="Invalid model name"
        )

    try:

        # Step 2: Generate AI response
        response = get_response_from_ai_agents(
            request.model_name,
            request.messages,
            request.allow_search,
            request.system_prompt
        )

        # Step 3: Update conversation history
        updated_messages = [
            message.model_dump()
            for message in request.messages
        ]

        updated_messages.append({
            "role": "assistant",
            "content": response
        })

        logger.info("Successfully generated AI response")

        # Step 4: Return response and conversation history
        return {
            "conversation_id": request.conversation_id,
            "response": response,
            "messages": updated_messages
        }

    except Exception as e:

        logger.exception("Error during AI response generation")

        raise HTTPException(
            status_code=500,
            detail=str(
                CustomException(
                    "Failed to get AI response",
                    error_detail=e
                )
            )
        )
