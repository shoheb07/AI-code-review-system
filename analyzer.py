import subprocess

def run_pylint(file):

    result = subprocess.run(
        ["pylint", file],
        capture_output=True,
        text=True
    )

    return result.stdout


def run_radon(file):

    result = subprocess.run(
        ["radon", "cc", file],
        capture_output=True,
        text=True
    )

    return result.stdout
