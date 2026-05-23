"""Mock Ticketing API implementation."""
import json
import logging
import random
import string

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_ticket(title: str, description: str, priority: str = "Medium") -> str:
    """
    Simulates creating a ticket in a ticketing system like ServiceNow or Jira.
    """
    logger.info(f"Creating ticket: {title} ({priority})")

    # Generate a random mock ticket ID
    ticket_id = "INC" + "".join(random.choices(string.digits, k=7))

    response = {
        "status": "success",
        "ticket_id": ticket_id,
        "message": f"Ticket {ticket_id} created successfully."
    }

    logger.info(f"Ticket created successfully: {ticket_id}")
    return json.dumps(response)

if __name__ == "__main__":
    # Test ticket creation
    print(create_ticket("Monitor broken", "My left monitor will not turn on.", "High"))
