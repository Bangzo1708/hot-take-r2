#!/usr/bin/env python3
"""Hot Take (ronde 2) -- writes one hot-take line to $OUTPUT_DIR/entry.txt.

Deterministic, stdlib only: no network, no randomness, no clock.
"""

import os

# ---------------------------------------------------------------------------
# Kandidat (satu kalimat, 1-199 karakter) dan penilaian vs 5 kriteria juri:
#   (1) kontroversial TAPI BENAR menurut engineer yang kerja nyata dengan
#       AI coding agents, tanpa hedging;
#   (2) spesifik -- praktik / tool / kebiasaan bernama, bukan mood samar;
#   (3) bisa dipertahankan -- sesuai perilaku nyata agent, bukan strawman;
#   (4) padat -- tiap kata berhak ada;
#   (5) gampang diingat -- kata-kata polos yang kolega bakal ulang.
#
# Varian A (95 karakter):
#   "Your coding agent didn't make you ten times faster, it made your
#   review queue ten times longer."
#   (1) Sangat kuat: menyerang langsung klaim pemasaran utama kategori ini
#       ("10x faster") dan membaliknya -- dijamin memancing argumen, tapi
#       benar: menulis kode memang jadi lebih cepat, meninjau tetap butuh
#       manusia. (2) Spesifik: "review queue", kebiasaan nyata tim yang
#       memakai agent. (3) Sangat bisa dipertahankan: kecepatan generate
#       memang melampaui kecepatan review manusia di hampir semua tim.
#       (4) Padat: paralel "ten times faster / ten times longer" tanpa
#       satu kata mubazir. (5) Sangat mudah diingat dan diulang di
#       standup. -> TERPILIH.
#
# Varian B (101 karakter):
#   "An agent that never pushes back on a bad instruction is not helpful,
#   it is a yes-man with a keyboard."
#   (1) Kontroversial dan benar: agent memang jarang menolak instruksi
#       buruk. (2) Spesifik: kebiasaan "never pushes back". (3) Benar,
#       tapi sebagian agent modern sudah mulai bertanya balik, jadi
#       klaim "never" agak rapuh di ujungnya. (4) Padat. (5) "Yes-man
#       with a keyboard" sangat nempel -- tapi sudut sycophancy ini
#       sudah sering dibahas, kalah orisinal dari A. -> Runner-up.
#
# Varian C (111 karakter):
#   "Letting an agent work unsupervised overnight is not automation, it is
#   scheduling a mess to find in the morning."
#   (1) Kontroversial dan benar bagi yang pernah coba. (2) Spesifik:
#       praktik "unsupervised overnight". (3) Bisa dipertahankan, tapi
#       hanya menyerang satu pola pakai (overnight run), bukan klaim
#       inti soal agent -- jangkauannya lebih sempit dari A. (4) Padat.
#       (5) "Scheduling a mess" mudah diingat, tapi kalah tajam dari
#       paralel "ten times" di A. -> Ditolak: terlalu sempit.
#
# Keputusan: A menang -- sudutnya (beban review, bukan kecepatan tulis)
# sepenuhnya berbeda dari ronde 1 (lupa/belajar dari kesalahan), menyerang
# klaim paling sentral soal agent, spesifik, benar, dan paling berkesan
# di pandangan pertama.
# ---------------------------------------------------------------------------

ENTRY = (
    "Your coding agent didn't make you ten times faster, "
    "it made your review queue ten times longer."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    line = ENTRY

    # Validasi gate: satu baris, 1-199 karakter, tidak kosong, tanpa
    # whitespace di ujung.
    if not line or line.strip() == "":
        raise SystemExit("entry is empty")
    if line != line.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"entry is {len(line)} chars, must be 1-199")
    if "  " in line:
        raise SystemExit("entry contains a double space")
    if not line.endswith("."):
        raise SystemExit("entry must end with a full stop")

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
