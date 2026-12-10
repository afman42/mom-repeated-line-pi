import os


ENTRY_TEXT = "Sudah makan belum? Jangan bilang 'sudah' kalau cuma ngopi — duduk, Ibu panaskan nasinya; pulang dengan perut kosong itu dosa Ibu, bukan kamu."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 200
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry:
        entry.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
