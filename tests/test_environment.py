
import importlib


def test_required_dependencies():
    """Verify that required project dependencies are available."""
    dependencies = [
        "requests",
        "pandas",
        "pyarrow",
        "dotenv",
    ]

    for dependency in dependencies:
        assert importlib.import_module(dependency) is not None
