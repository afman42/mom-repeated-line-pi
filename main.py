import os


text = "Sudah makan belum? Jangan bilang 'sudah' kalau cuma ngopi — duduk, Ibu panaskan nasinya; pulang dengan perut kosong itu dosa Ibu, bukan kamu."
assert 1 <= len(text) <= 200
assert "\n" not in text and "\r" not in text

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(text)
