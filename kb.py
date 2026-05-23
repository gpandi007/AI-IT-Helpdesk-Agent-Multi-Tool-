"""Mock Knowledge Base (RAG) implementation."""
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Mock IT Articles
ARTICLES = [
    {
        "id": "KB001",
        "title": "How to reset your corporate password",
        "keywords": ["password", "reset", "forgot", "login", "locked"],
        "content": "To reset your password, go to https://identity.company.com, click 'Forgot Password', and follow the multi-factor authentication steps using your Duo mobile app."
    },
    {
        "id": "KB002",
        "title": "Troubleshooting VPN connection issues",
        "keywords": ["vpn", "connection", "cisco", "anyconnect", "network"],
        "content": "If you cannot connect to the VPN: 1. Restart the Cisco AnyConnect client. 2. Verify your internet connection. 3. Ensure you are selecting the 'Default' profile. If it still fails, contact IT."
    },
    {
        "id": "KB003",
        "title": "Requesting access to a new software application",
        "keywords": ["software", "request", "access", "install", "app"],
        "content": "To request new software, open the self-service portal, navigate to 'Software Catalog', select the application you need, and submit the request. Manager approval may be required."
    },
    {
        "id": "KB004",
        "title": "Setting up email on a mobile device",
        "keywords": ["email", "mobile", "phone", "outlook", "setup"],
        "content": "Install the Microsoft Outlook app from the App Store or Google Play. Open the app, enter your corporate email address, and authenticate using Single Sign-On (SSO)."
    }
]

def search_kb(query: str) -> str:
    """
    Simulates a vector search or RAG process by simple keyword matching.
    Returns the top matching article's content or a 'not found' message.
    """
    logger.info(f"Searching KB for query: '{query}'")
    query_lower = query.lower()

    best_match = None
    max_score = 0

    for article in ARTICLES:
        score = sum(1 for keyword in article["keywords"] if keyword in query_lower)

        if score > max_score:
            max_score = score
            best_match = article

    if best_match and max_score > 0:
        logger.info(f"Found match: {best_match['id']}")
        return json.dumps({
            "status": "success",
            "article_id": best_match["id"],
            "title": best_match["title"],
            "content": best_match["content"]
        })
    else:
        logger.info("No matching KB article found.")
        return json.dumps({
            "status": "not_found",
            "message": "No relevant knowledge base article found for your query."
        })

if __name__ == "__main__":
    # Test the KB search
    print(search_kb("I forgot my password and am locked out"))
    print(search_kb("My VPN is not connecting"))
    print(search_kb("My monitor is broken"))
