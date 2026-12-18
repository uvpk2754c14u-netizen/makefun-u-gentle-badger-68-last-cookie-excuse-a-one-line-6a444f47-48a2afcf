import subprocess
import sys
import os

# Change to the bot directory
bot_dir = r"C:\Users\kz998\Desktop\MakeFun4B\work\u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47\bot"
os.chdir(bot_dir)

result = subprocess.run(
    [sys.executable, "-m", "unittest", "test_main", "-v"],
    capture_output=True,
    text=True,
)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("RETURN CODE:", result.returncode)