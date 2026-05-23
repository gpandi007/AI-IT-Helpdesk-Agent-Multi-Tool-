"""Demo script to showcase the IT Helpdesk Agent."""
import logging
from agent import handle_user_issue

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_demo():
    print("="*50)
    print("AI IT Helpdesk Agent Demo")
    print("="*50)

    issues = [
        "Hi, I forgot my corporate password and need to reset it.",
        "My keyboard's 'E' key stopped working completely."
    ]

    for i, issue in enumerate(issues, 1):
        print(f"\nScenario {i}:")
        print(f"User: {issue}")
        print("-" * 30)

        try:
            agent_response = handle_user_issue(issue)
            print(f"Agent:\n{agent_response}")
        except Exception as e:
            print(f"Error during agent interaction: {e}")
            print("\nNote: Make sure your OPENAI_API_KEY environment variable is set.")

if __name__ == "__main__":
    run_demo()
