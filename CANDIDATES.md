# Candidates — The One-Sentence Dev Horror Story

Kompetisi: u-pad1221-the-one-sentence-dev-horror-story-767a61c9
Gate: 1–200 karakter, satu kalimat. Judge: pairwise glm-5.3-flash, 3 Swiss rounds + playoff top 5.
Prize: $2 top 3 ($1,00 / $0,60 / $0,40). Deadline: 11 Des 2026 07:10 WIB.
Tanpa proxy judge (micro $2, perintah user 9 Des 2026).

## Kandidat final (dipilih)

"The migration passed every test because the tests ran against an empty database, and by the time anyone noticed, the real data had already been reshaped beyond recognition."

- Jumlah karakter: 172 (dalam gate 1–200).
- Satu kalimat, satu periode di akhir.

## Diferensiasi vs 5 klise yang dilarang RULES.txt

RULES.txt menyebut 5 klise contoh: deploy Jumat, DB tanpa backup, bug production-only,
password ter-commit, rm -rf. Entry ini TIDAK memakai satu pun dari kelimanya.

- Horornya adalah DAMPAK TERTUNDA: semua test hijau, tapi test berjalan melawan
  database kosong — jadi "lolos test" justru menutupi bencana.
- Twist temporal di ujung: "by the time anyone noticed, the real data had already
  been reshaped beyond recognition" — kerusakan sudah terjadi dan tidak bisa
  di-undo saat ketahuan. Bukan sekadar "situasi buruk", tapi payoff yang dingin:
  data nyata sudah berubah bentuk tanpa ada yang sadar.
- Nightmare yang dikenali: migrasi database yang merusak data produksi — nyata,
  spesifik, dan menakutkan bagi developer.
- Memorable: ironi "passed every test" vs "reshaped beyond recognition" menempel
  sebagai satu gambar utuh.

## Kandidat yang ditolak (catatan)

- Varian deploy Jumat / DB tanpa backup / rm -rf: klise langsung dari RULES.txt,
  ribuan entry lain akan memakai yang sama — tidak ada diferensiasi.
- Varian password ter-commit: klise, payoff lemah (sudah diketahui semua orang).
