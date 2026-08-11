from coregraft_test_python_min import hello


def test_hello() -> None:
    assert "coregraft-test-python-min" in hello()
