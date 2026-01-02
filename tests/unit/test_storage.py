from todo.models import Task

def test_add_task(store):
    task = store.add_task("Test Task", "Test Desc")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Desc"
    assert not task.is_completed
    assert len(store.get_all_tasks()) == 1

def test_get_all_tasks(store):
    store.add_task("T1")
    store.add_task("T2")
    tasks = store.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2

def test_delete_task(store):
    store.add_task("T1")
    assert store.delete_task(1)
    assert len(store.get_all_tasks()) == 0
    assert not store.delete_task(99)

def test_toggle_task(store):
    store.add_task("T1")
    task = store.toggle_task(1)
    assert task.is_completed
    task = store.toggle_task(1)
    assert not task.is_completed
    assert store.toggle_task(99) is None

def test_update_task(store):
    store.add_task("T1", "D1")
    task = store.update_task(1, title="New Title", description="New Desc")
    assert task.title == "New Title"
    assert task.description == "New Desc"
    # Partial update
    task = store.update_task(1, title="Just Title")
    assert task.title == "Just Title"
    assert task.description == "New Desc"
    assert store.update_task(99, title="X") is None

