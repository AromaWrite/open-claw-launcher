import subprocess
import threading


class CommandExecutor:

    def __init__(self, console):
        self.console = console

    def execute(self, command):

        if not command:
            return

        thread = threading.Thread(
            target=self.run,
            args=(command,),
            daemon=True
        )

        thread.start()

    def run(self, command):

        self.console.append(f"> {command}\n")

        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        for line in process.stdout:
            self.console.append(line.rstrip())

        process.wait()

        self.console.append("")