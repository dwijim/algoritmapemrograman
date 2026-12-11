"""
-----------------------------------------------

Nama file program baca.py
Program membaca dan menampilkan isi file "ipk.dat"
File data berformat berkas teks
Format tiap baris: npm;nama;ipk
Pembatas antar data adalah tanda ; (titik koma)

-----------------------------------------------
"""

import os

def hapus_layar():
    """Menghapus tampilan layar terminal."""
    os.system("cls" if os.name == "nt" else "clear")


def main():

  hapus_layar()

  # Buka file data untuk dibaca
  berkas = open("ipk.dat", "r")

  # Baca file baris demi baris
  for data_ipk in berkas:
      # Hapus enter di akhir baris, lalu pisahkan berdasarkan titik koma
      npm, nama, ipk = data_ipk.strip().split(";")

      # Tampilkan data
      print(npm, nama, ipk)

  # Tutup file setelah selesai dibaca
  berkas.close()


if __name__ == "__main__":
    main()

