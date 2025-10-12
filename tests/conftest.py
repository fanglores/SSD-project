import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session", autouse=True)
def init_db():
    init_script = ROOT / "scripts" / "init_db.py"
    subprocess.check_call([sys.executable, str(init_script)])
    yield
