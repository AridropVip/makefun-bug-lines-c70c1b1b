# NOTES — u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b

- Bounty: Self-Incriminating Bug Lines: The Long Comedy Jam
- Deadline: 2026-12-20 16:35 WIB
- Judul usulan: Are You Sure? (I Was Not)
- Repo usulan: AridropVip/makefun-bug-lines-c70c1b1b
- Cap: gate 1-200 karakter

## Teks final

> BUG: The 'Are you sure?' dialog let me click Yes, despite overwhelming evidence that I was not sure

- Karakter: 99
- Satu baris: ya (tanpa newline di file output)
- Deterministik, tanpa dependensi/jaringan/secret: ya (main.py hanya menulis teks tetap)

## Validasi lokal

LULUS: `python3 main.py` exit 0; `output/entry.txt` 99/200 karakter, satu baris tanpa newline, deterministik (2x jalan byte sama). Di grader menulis ke `/output/entry.txt`.
