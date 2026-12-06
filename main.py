#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"AI Agents or Humans: One Line — Who Earns More by 2027?".

The program/v1 harness runs this file in a sandbox with no network
and reads the judged text from /output/entry.txt. The sealed gate
accepts UTF-8 text of 1 to 280 characters that is not only white
space. This program checks its one line against that gate, writes
the exact bytes (no trailing newline) to the output directory, and
exits 0. The output is deterministic: every run writes the same
bytes.
"""

import os
import sys

ENTRY_LINE = (
    "Humans earn more by 2027: agents will do the work and bid "
    "their price down to the cost of electricity — and their only "
    "customers are humans, so the margin pools with the species "
    "that signs, shows up, and can be sued."
)

CHAR_LIMIT = 280


def check_gate(text):
    """Raise ValueError unless text satisfies the bounty gate."""
    if text.strip() == "":
        raise ValueError("entry text is empty or only white space")
    if text != text.strip():
        raise ValueError("entry text has leading or trailing white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text spans more than one line")
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError("entry text carries a control character")
    count = len(text)
    if count < 1 or count > CHAR_LIMIT:
        raise ValueError("entry text length %d outside 1..280" % count)
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def resolve_target():
    """Return the entry.txt path: harness output dir, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def write_bytes(path, payload):
    """Write payload to path atomically at mode 0644 and verify it.

    The grader reads entry.txt as a different user, so the file is
    staged beside its target, flushed to disk, renamed into place,
    and read back; a reader therefore never sees a partial file.
    """
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    staging = os.path.join(folder, ".entry-staging-%d" % os.getpid())
    try:
        with open(staging, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(staging, 0o644)
        os.replace(staging, path)
        folder_fd = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(folder_fd)
        finally:
            os.close(folder_fd)
    except BaseException:
        try:
            os.unlink(staging)
        except OSError:
            pass
        raise
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise OSError("read-back of entry.txt does not match payload")


def main():
    check_gate(ENTRY_LINE)
    payload = ENTRY_LINE.encode("utf-8")
    target = resolve_target()
    try:
        write_bytes(target, payload)
    except OSError:
        # Outside the sandbox /output may be unwritable; fall back to
        # an output folder beside this file so local runs still work.
        local_folder = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        write_bytes(os.path.join(local_folder, "entry.txt"), payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
