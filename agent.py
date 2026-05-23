import json
import logging
import os
from openai import OpenAI
from dotenv import load_dotenv

from kb import search_kb
from ticket_api import create_ticket

# Load from the visible config file instead of the default hidden .env
load_dotenv("config.env")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize OpenAI client
# Ensure OPENAI_API_KEY is set in the environment or .env file
client = OpenAI()

def handle_user_issue(user_message: str) -> str:
    """
    Handles a user issue by acting as an IT Helpdesk Agent.
    It uses OpenAI's function calling to search the KB and create tickets if necessary.
    """

    tools = [
        {
            "type": "function",
            "function": {
                "name": "search_kb",
                "description": "Searches the IT Knowledge Base for articles relevant to the user's issue.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "The search query to look for in the knowledge base."
                        }
                    },
                    "required": ["query"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "create_ticket",
                "description": "Creates an IT support ticket if the issue cannot be resolved via the Knowledge Base.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {
                            "type": "string",
                            "description": "A short, descriptive title for the ticket."
                        },
                        "description": {
                            "type": "string",
                            "description": "A detailed description of the user's issue."
                        },
                        "priority": {
                            "type": "string",
                            "enum": ["Low", "Medium", "High", "Critical"],
                            "description": "The priority level of the ticket."
                        }
                    },
                    "required": ["title", "description"]
                }
            }
        }
    ]

    messages = [
        {
            "role": "system",
            "content": (
                "You are an AI IT Helpdesk Agent. "
                "Your goal is to resolve employee issues quickly. "
                "1. Always search the Knowledge Base (KB) first using the 'search_kb' tool to find relevant articles. "
                "2. If an article is found, provide the solution to the user clearly. "
                "3. If no relevant article is found in the KB, use the 'create_ticket' tool to create a support ticket for them and provide them the ticket ID. "
                "Be polite and professional."
            )
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    logger.info("Sending initial request to OpenAI...")

    # We may need multiple iterations if tools are called in sequence
    for _ in range(5): # Max iterations
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        response_message = response.choices[0].message

        # If the model wants to call a function
        if response_message.tool_calls:
            # We must append the assistant's message with the tool_calls
            messages.append(response_message)

            for tool_call in response_message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)

                logger.info(f"Agent called tool: {function_name} with args: {function_args}")

                if function_name == "search_kb":
                    function_response = search_kb(function_args.get("query"))
                elif function_name == "create_ticket":
                    function_response = create_ticket(
                        title=function_args.get("title"),
                        description=function_args.get("description"),
                        priority=function_args.get("priority", "Medium")
                    )
                else:
                    function_response = json.dumps({"error": "Unknown function"})

                # Append the tool response
                messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": function_response,
                })
        else:
            # The model has given a final text response
            return response_message.content

    return "Sorry, I am unable to process your request at this time."

if __name__ == "__main__":
    # A quick test if run directly (requires OPENAI_API_KEY)
    print("Testing Agent...")
    try:
        reply = handle_user_issue("My VPN is dropping constantly.")
        print(f"Agent Reply: {reply}")
    except Exception as e:
        print(f"Error testing agent: {e}")
