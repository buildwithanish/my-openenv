TASKS = [
    {
        "id": "task_1",
        "name": "EASY - Only classification",
        "description": "Classify a ticket about being charged twice.",
        "initial_state": {
            "ticket": "I was charged twice for my subscription this month.",
            "correct_category": "billing",
            "required_info": [],
            "resolution_status": "open",
            "flags": set(),
            "step_count": 0,
            "conversation_history": ["User: I was charged twice for my subscription this month."]
        }
    },
    {
        "id": "task_2",
        "name": "MEDIUM - Classification and relevant question",
        "description": "Classify a ticket about not being able to login and ask a relevant question.",
        "initial_state": {
            "ticket": "I can't login to my account.",
            "correct_category": "account",
            "required_info": ["login_issue_type"],
            "resolution_status": "open",
            "flags": set(),
            "step_count": 0,
            "conversation_history": ["User: I can't login to my account."]
        }
    },
    {
        "id": "task_3",
        "name": "HARD - Full resolution",
        "description": "Classify, ask details, issue refund, and close ticket.",
        "initial_state": {
            "ticket": "Refund not received after cancellation.",
            "correct_category": "billing",
            "required_info": ["refund_details"],
            "resolution_status": "open",
            "flags": set(),
            "step_count": 0,
            "conversation_history": ["User: Refund not received after cancellation."]
        }
    }
]
