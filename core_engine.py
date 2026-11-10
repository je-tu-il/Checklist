# -*- coding: utf-8 -*-
"""Visual Checklist & Habit Streak Engine"""
def calculate_checklist_completion(tasks_list):
    total = len(tasks_list)
    if total == 0:
        return {"percentage": 100.0, "completed": 0, "total": 0}
    done = sum(1 for t in tasks_list if t.get("done"))
    return {
        "total": total,
        "completed": done,
        "percentage": round((done / total) * 100.0, 1),
        "status": "ALL_DONE" if done == total else "IN_PROGRESS"
    }
