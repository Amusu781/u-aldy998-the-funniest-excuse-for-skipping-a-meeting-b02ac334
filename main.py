"""The funniest excuse for skipping a meeting.

Writes a single line (1-140 characters) to /output/entry.txt:
a deadpan, specific excuse -- the dentist moved a filling to just
before the meeting, and the anaesthetic outlasts it, so the speaker
would contribute nothing but drool. Three beats: the missed meeting,
the rescheduled appointment, the drooling punchline.
"""

import os
import shutil

LINE = "Sorry, I can't make the 2pm \u2014 my dentist moved my filling to 1:30 and I'm numb till 4, so I'd just be drooling on mute."


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
