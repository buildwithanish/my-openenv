# SupportDeskEnv

## 1. Project Description
SupportDeskEnv is a real-world simulation environment of a customer support ticket resolution system. It implements the OpenEnv standard API setup, allowing AI agents to systematically test their reasoning and action-taking capabilities against structured, deterministic tasks.

## 2. Real-World Relevance
Handling customer support efficiently is crucial in modern business. This environment benchmarks AI agents acting as customer support representatives, testing their ability to read tickets, interact via simulated chat, take concrete actions (e.g., issue refunds), and successfully close tickets without hallucinating or infinite looping.

## 3. Action Space
* `classify_ticket(category: str)`: Set the ticket category.
* `ask_user(question: str)`: Ask the user a clarifying question.
* `respond_to_user(message: str)`: Give an informative response.
* `issue_refund(amount: str)`: Attempt to issue a refund.
* `escalate_ticket(reason: str)`: Escalate the ticket to human staff.
* `close_ticket()`: Conclude and close the ticket.

## 4. Observation Space
- `ticket_text` (str): original problem description.
- `conversation_history` (list[str]): full message transcript.
- `current_status` (str): whether open, escalated, or closed.
- `last_action_error` (bool): indicates whether the last action failed (e.g., missing info before refunding).

## 5. Task Explanations
* **Task 1 (Easy):** Only requires classification. The agent expects to see a simple billing ticket and classify it correctly (`category: billing`).
* **Task 2 (Medium):** The agent must classify the issue and correctly ask a predefined question related to password resets to help the user login.
* **Task 3 (Hard):** The agent must classify the problem as a billing issue, ask for missing details, wait for the mock user response, execute a required action (`issue_refund`), and then cleanly close the ticket.

## 6. Setup Instructions
1. Install Python 3.10.
2. Ensure you have the required dependencies:
```bash
pip install -r requirements.txt
```

## 7. Run Instructions
Execute inference directly testing the deterministic baseline / OpenAI API depending on your configuration key:
```bash
export OPENAI_API_KEY="your-api-key"
python inference.py
```
*(If no valid API key is available, the inference.py script falls back to a perfect deterministic agent baseline)*.

## 8. Docker Usage
```bash
docker build -t supportdesk-env .
docker run --rm -e OPENAI_API_KEY="your-api-key" supportdesk-env
```

## 9. HF Deployment Steps
To deploy this environment structure to HuggingFace Spaces:
1. Create a new Space using the Docker template.
2. Upload this folder's contents (`supportdesk_env`) to the space.
3. Configure your API secrets in HF UI if needed.
4. HF will automatically build and run the provided Dockerfile.

## 10. Baseline Scores
Using the deterministic / rule-based baseline included in `inference.py`, the exact scores achieved are:
- Task 1: 1.0 (100%)
- Task 2: 1.0 (100%)
- Task 3: 1.0 (100%)
