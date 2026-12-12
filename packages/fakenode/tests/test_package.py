import importlib


def test_package_imports_with_version() -> None:
    module = importlib.import_module("tw_fakenode")
    assert module.__version__ == "0.0.0"
