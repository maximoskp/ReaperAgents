import os
import sys
import subprocess
import json

from pathlib import Path
from dotenv import load_dotenv


load_dotenv()

REAPERD_PATH = Path(
    os.environ["REAPERD_PATH"]
).expanduser().resolve()

REAPERD_SCRIPT = REAPERD_PATH / "reaperd.py"


class ReaperClient:

    def __init__(self):
        if not REAPERD_SCRIPT.exists():
            raise FileNotFoundError(
                f"reaperd.py not found: {REAPERD_SCRIPT}"
            )
    # end init

    def execute(self, *args):
        result = subprocess.run(
            [
                sys.executable,
                str(REAPERD_SCRIPT),
                *args,
            ],
            cwd=REAPERD_PATH,
            capture_output=True,
            text=True,
            check=True,
        )

        return result.stdout
    # end execute

    def send(self, command_file, wait=True):
        args = ["send", str(command_file)]

        if wait:
            args.append("--wait")

        output = self.execute(*args)
        # return output
        return json.loads(output)
    # end send

    def cmd(self, command_file, wait=True):
        args = ["cmd", str(command_file)]

        if wait:
            args.append("--wait")

        output = self.execute(*args)
        # return output
        return json.loads(output)
    # end send