import pytest
from todo.storage import InMemoryStore

@pytest.fixture
def store():
    return InMemoryStore()
