
import pytest

from taskmanager import core


def test_add_task_defaults_to_medium_priority():
    tasks = core.add_task([], "Write report")
    assert tasks[0]["priority"] == "medium"


def test_add_task_stores_given_priority():
    tasks = core.add_task([], "Write report", "high")
    assert tasks[0]["priority"] == "high"


def test_add_task_rejects_invalid_priority():
    with pytest.raises(ValueError):
        core.add_task([], "Write report", "urgent")


def test_tasks_with_priority_filters_matching_tasks():
    tasks = []
    tasks = core.add_task(tasks, "High one", "high")
    tasks = core.add_task(tasks, "Low one", "low")
    tasks = core.add_task(tasks, "Another high", "high")

    high_tasks = core.tasks_with_priority(tasks, "high")

    assert [task["title"] for task in high_tasks] == ["High one", "Another high"]


def test_tasks_with_priority_preserves_order_and_no_match_is_empty():
    tasks = core.add_task([], "Only high", "high")
    assert core.tasks_with_priority(tasks, "low") == []


def test_tasks_with_priority_does_not_mutate_input():
    tasks = core.add_task([], "High one", "high")
    original = list(tasks)
    core.tasks_with_priority(tasks, "high")
    assert tasks == original
