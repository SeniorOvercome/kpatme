# free signals: https://194-242-56-10.sslip.io/m/gh
import pytest
from pathlib import Path

@pytest.fixture
def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]
