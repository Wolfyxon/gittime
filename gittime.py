import os
import sys
import subprocess

FORMAT_ARG = "--pretty=format:%at"
DEFAULT_THRESHOLD = 60 * 30

def get_string(dir: str = None) -> str:
    cwd = os.getcwd()
    os.chdir(dir)
    
    out = subprocess.getoutput(f"git log {FORMAT_ARG}")
    os.chdir(cwd)

    return out

def get_timestamps(dir: str) -> list[int]:
    lines = get_string(dir).split("\n")

    res = []

    for i in lines:
        res.append(int(i))

    return res

def estimate_time(dir: str, threshold = DEFAULT_THRESHOLD) -> int:
    sum = 0
    timestamps = get_timestamps(dir)

    for i in range(len(timestamps) - 1):
        current = timestamps[i]
        next = timestamps[i + 1]

        diff = current - next

        if diff < threshold:
            sum += diff

    return sum

def main():
    dir = sys.argv[1]

    hours = estimate_time(dir) / 60 / 60
    print(hours)

if __name__ == "__main__":
    main()