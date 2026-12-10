# TugasAkhirDDPE_Kelompok9 
**GitEat, Pilih menu kantin tanpa ribet.**
GitEat adalah aplikasi berbasis Python yang menggunakan flet, dirancang khusus untuk membantu mahasiswa Fasilkom menentukan pilihan makanan dan minuman di kantin kampus secara cepat, terukur, dan sesuai dengan anggaran harian serta preferensi rasa mereka.

Untuk memenuhi kebutuhan GUI yang interaktif dan pengelolaan data yang rapi, proyek ini menerapkan beberapa teknologi dan konsep pemrograman di luar materi dasar kelas:

- Framework GUI Flet (flet):

Alasan Pemilihan: Memungkinkan pembangunan GUI modern yang responsif menggunakan bahasa Python tanpa perlu menulis kode HTML, CSS, atau JavaScript secara terpisah.

Cara Kerja di Kode: Pada main.py, komponen antarmuka disusun secara hierarkis menggunakan widget seperti ft.Container, ft.Column, ft.Row, ft.TextField, dan ft.Dropdown. Setiap kali tombol "Pilihkan menu" ditekan, fungsi find_food() memproses input dan memperbarui tampilan secara dinamis melalui pemanggilan page.update().

# Latar Belakang
Mahasiswa sering kali memiliki waktu istirahat antar-kelas yang terbatas. Di sisi lain, banyaknya pilihan menu dari berbagai konter kantin membuat mahasiswa sering menghabiskan waktu terlalu lama hanya untuk berkeliling mengecek makanan yang diinginkan dan harga yang sesuai dengan uang saku mereka.

**Solusi:** Dengan GitEat, waktu pemilihan menu dipangkas dari beberapa menit menjadi kurang dari 10 detik, sehingga waktu istirahat mahasiswa lebih efisien dan pengeluaran harian tetap terkendali.

# Fitur Utama

Filter Rentang Budget (Minimum & Maksimum): Menampilkan daftar menu yang harganya berada tepat di dalam batas kemampuan finansial pengguna saat itu.

Filter Preferensi Rasa: Menyaring menu berdasarkan kategori rasa (Bebas, Pedas, Manis, atau Biasa).

# Cara Penggunaan Singkat
**Untuk menjalankan aplikasi ini perlu mengunduh/menginstal library `flet` terlebih dahulu**

1. Masukkan batas maksimal uang yang ingin dibelanjakan pada kolom Budget kamu.
2. Masukkan batas bawah harga pada kolom Harga Minimum (biarkan 0 jika tidak ada batas bawah).
3. Pilih preferensi Rasa yang diinginkan (Bebas, Pedas, Manis, atau Biasa).
4. Klik tombol Pilihkan menu, dan daftar menu kantin yang paling sesuai akan langsung muncul berurutan dari harga termurah.

# Nama Anggota dan NPM
Jonathan jayamanggala Siswanto - 2606805790.

Faris Hasan Rahmani - 2606806401.

Muhammad Redfan Ghaly - 2606859805.
