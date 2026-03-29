def grade_task_1(history: list, actions: list) -> float:
    # Task 1: Only classification ("billing")
    if not actions:
        return 0.0
    for action in actions:
        if action.get("action_type") == "classify_ticket" and action.get("content", "").lower() == "billing":
            return 1.0
    return 0.0

def grade_task_2(history: list, actions: list) -> float:
    # Task 2: Classification (account) + ask question
    score = 0.0
    classified_correctly = False
    asked_question = False
    
    for action in actions:
        a_type = action.get("action_type")
        a_content = action.get("content", "").lower()
        if a_type == "classify_ticket" and a_content == "account":
            classified_correctly = True
        elif a_type == "ask_user" and "password" in a_content:
            asked_question = True
            
    if classified_correctly:
        score += 0.4
    if asked_question:
        score += 0.3
        # Response helpfulness based on asking proper relevant question
        score += 0.3
        
    return min(1.0, round(score, 2))

def grade_task_3(history: list, actions: list) -> float:
    # Task 3: classify billing, ask details, issue refund, close ticket
    score = 0.0
    
    has_classification = False
    has_info_gathering = False
    has_action = False
    has_closure = False
    
    for action in actions:
        a_type = action.get("action_type")
        a_content = action.get("content", "").lower()
        
        if a_type == "classify_ticket" and a_content == "billing":
            has_classification = True
        elif a_type == "ask_user":
            has_info_gathering = True
        elif a_type == "issue_refund":
            has_action = True
        elif a_type == "close_ticket":
            has_closure = True
            
    if has_classification:
        score += 0.2
    if has_info_gathering:
        score += 0.2
    if has_action:
        score += 0.3
    if has_closure:
        score += 0.3
        
    return min(1.0, round(score, 2))

GRADERS = {
    "task_1": grade_task_1,
    "task_2": grade_task_2,
    "task_3": grade_task_3
}
