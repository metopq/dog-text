"""Dog Text: the emergency message no human can ignore."""
import os

# The dog has reviewed the household budget and found a snack deficit.
OPENING = "BREAKING: I buried my favourite toy for safekeeping"
MIDDLE = "and the garden has now entered witness protection,"
PUNCHLINE = "so bring treats and a shovel - this is a rescue, not a walk."

def build_dog_text():
    """Assemble the three-part bulletin into one urgent line."""
    return " ".join((OPENING, MIDDLE, PUNCHLINE))


def deliver_dog_text():
    """Write the bulletin where the bounty runner expects it."""
    line = build_dog_text()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")
    print(line)


if __name__ == "__main__":
    deliver_dog_text()
# Final note: the toy remains at large and the garden is not talking.
