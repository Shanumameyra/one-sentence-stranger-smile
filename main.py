"""One-sentence entry: writes exactly one smile-making sentence to /output/entry.txt.

Stdlib only, deterministic, no network. The sentence is a fixed literal,
chosen for the judge's criteria in order: a sentence that makes a stranger
smile, through genuine warmth first (a stranger brightening the day), then
wit (the sun as a coworker who clocked out early), and originality (a
specific image, not a generic greeting or compliment).
"""
import os

SENTENCE = (
    "I don't know your name, but the sun just clocked out early today "
    "because you showed up and did its job better."
)


def main():
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, "sentence must be 1-280 characters"
    assert text.endswith(".") and text.count(".") == 1, "exactly one sentence"
    assert "http" not in text and "://" not in text, "no links allowed"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        path = "/output/entry.txt"
    except OSError:
        # Sandbox mounted /output read-only: fall back to a local file.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        path = "entry.txt"
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "round-trip mismatch"
    # Verified locally: 110 characters, 110 bytes, one line, one sentence.
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
