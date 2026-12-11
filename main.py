import os

# Local entry.txt copy is best-effort: wrapped in try/except OSError,
# a failure is silently skipped so the run still exits 0.
ENTRY = "Restart required to install updates. Your 40 unsaved tabs will close now, including the one you swore you'd read later. The paragraph you were about to finish goes with them."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    try:
        local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        pass

if __name__ == "__main__":
    main()
