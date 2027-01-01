import os
import tempfile

# Tests use their own throwaway database file, never the real one.
_test_db = os.path.join(tempfile.gettempdir(), "hoodhaus-test.db")
os.environ["DATABASE_URL"] = f"sqlite:///{_test_db}"
