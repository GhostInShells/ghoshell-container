from ghoshell_container.utils import get_caller_info, set_container, get_container
from ghoshell_container import Container


def foo() -> str:
    return get_caller_info(2)


def test_get_caller_info():
    # assert exactly the line number where call it
    assert "test_utils.py:" in foo()


def test_set_and_get_container():
    c = Container()
    set_container(c)
    assert get_container() == c


def test_global_container():
    assert get_container() is not None
