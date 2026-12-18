from .models import Todo
from .pagination import paginate, total_pages


class TodoStore:
    def __init__(self) -> None:
        self._items: list[Todo] = []

    def add(self, title: str) -> Todo:
        todo = Todo(len(self._items) + 1, title)
        self._items.append(todo)
        return todo

    def list(self, page: int = 1, per_page: int = 10) -> list[Todo]:
        return paginate(self._items, page, per_page)

    def pages(self, per_page: int = 10) -> int:
        return total_pages(len(self._items), per_page)
