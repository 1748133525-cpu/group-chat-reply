"""Write one original reply that ends any group-chat argument."""

from pathlib import Path

REPLY = (
    "Motion passed: we blame the Wi-Fi, order snacks, "
    "and reconvene after eating like civilized gremlins."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validated_reply() -> str:
    """Return the reply only if it is a clean, single-line entry."""
    reply = " ".join(REPLY.split())
    assert 1 <= len(reply) <= 280, "Reply must be 1-280 characters."
    assert "\n" not in reply and "\r" not in reply, "Reply must be a single line."
    assert reply == reply.strip(), "Reply must not have surrounding whitespace."
    return reply


def main() -> None:
    reply = validated_reply()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(reply, encoding="utf-8")
    assert OUTPUT_PATH.read_text(encoding="utf-8") == reply, "Written entry mismatch."
    print(reply)


if __name__ == "__main__":
    main()
