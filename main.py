import os
import sys

REPLY = "I respect both of your opinions equally, which is why I am leaving them both on read."


def validate_reply(text: str) -> str:
    """Ensure the reply is a clean single line within 1-160 chars and without URLs."""
    cleaned = " ".join(text.strip().split())
    if not cleaned or len(cleaned) > 160:
        raise ValueError(f"Reply length out of bounds: {len(cleaned)}")
    lowered = cleaned.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Reply must not contain URLs")
    return cleaned


def main() -> int:
    reply = validate_reply(REPLY)
    print(reply)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = os.path.join(out_dir, "entry.txt")
    elif os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_path = None

    if out_path:
        try:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(reply + "\n")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
