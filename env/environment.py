import copy
from typing import Dict, Any, Tuple
from env.models import Observation, Action, Reward
from env.tasks import TASKS
from env.graders import GRADERS

class SupportDeskEnv:
    def __init__(self):
        self._current_task = None
        self._state = {}
        self._action_history = []
        
    def set_task(self, task_id: str):
        task = next((t for t in TASKS if t["id"] == task_id), None)
        if not task:
            raise ValueError(f"Task {task_id} not found.")
        self._current_task = task
        self.reset()
        
    def reset(self) -> Observation:
        if not self._current_task:
            self.set_task("task_1")
            
        self._state = copy.deepcopy(self._current_task["initial_state"])
        self._action_history = []
        
        return self._get_observation()
        
    def step(self, action: Action) -> Tuple[Observation, Reward, bool, Dict[str, Any]]:
        self._state["step_count"] += 1
        
        if self._state["step_count"] > 10:
            return self._get_observation(), Reward(value=-0.5), True, {"reason": "infinite loop"}
            
        a_type = action.action_type
        a_content = action.content
        reward_value = 0.0
        done = False
        last_error = False
        
        self._action_history.append({"action_type": a_type, "content": a_content})
        
        if a_type == "classify_ticket":
            if a_content.lower() == self._state["correct_category"]:
                reward_value += 0.3
            else:
                reward_value -= 0.3
        elif a_type == "ask_user":
            reward_value += 0.2
            self._state["conversation_history"].append(f"Agent: {a_content}")
            
            # Deterministic user simulation based on the task
            if self._current_task["id"] == "task_2" and "password" in a_content.lower():
                self._state["conversation_history"].append("User: Yes, I forgot my password.")
            elif self._current_task["id"] == "task_3":
                self._state["conversation_history"].append("User: Here are my order details: #12345.")
                if "refund_details" in self._state["required_info"]:
                    self._state["required_info"].remove("refund_details")
                    
        elif a_type == "respond_to_user":
            self._state["conversation_history"].append(f"Agent: {a_content}")
            
        elif a_type == "issue_refund":
            if self._current_task["id"] == "task_3" and len(self._state["required_info"]) == 0:
                reward_value += 0.4
                self._state["flags"].add("refunded")
            else:
                reward_value -= 0.3
                last_error = True
                
        elif a_type == "escalate_ticket":
            self._state["flags"].add("escalated")
            self._state["resolution_status"] = "escalated"
            done = True
            
        elif a_type == "close_ticket":
            self._state["resolution_status"] = "closed"
            done = True
            
            # evaluate task completion rewards
            if self._current_task["id"] == "task_1":
                if not any(a["action_type"] == "classify_ticket" for a in self._action_history):
                    reward_value -= 0.4 # premature close
                else:
                    reward_value += 0.5 # successful resolution
            elif self._current_task["id"] == "task_2":
                reward_value += 0.5
            elif self._current_task["id"] == "task_3":
                if "refunded" in self._state["flags"]:
                    reward_value += 0.5
                else:
                    reward_value -= 0.4
        else:
            last_error = True
            reward_value -= 0.3
            
        self._state["last_action_error"] = last_error
        
        info = {
            "score": 0.0
        }
        
        if done or self._state["step_count"] >= 10:
            done = True
            grader = GRADERS[self._current_task["id"]]
            info["score"] = grader(self._state["conversation_history"], self._action_history)
        
        return self._get_observation(), Reward(value=reward_value), done, info
        
    def _get_observation(self) -> Observation:
        return Observation(
            ticket_text=self._state["ticket"],
            conversation_history=self._state["conversation_history"],
            current_status=self._state["resolution_status"],
            last_action_error=self._state.get("last_action_error", False)
        )
        
    def state(self) -> Dict[str, Any]:
        s = copy.deepcopy(self._state)
        s["flags"] = list(s["flags"])
        return s
