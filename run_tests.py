import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "unittest", "test_main", "-v"],
    capture_output=True,
    text=True,
)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("RETURN CODE:", result.returncode)