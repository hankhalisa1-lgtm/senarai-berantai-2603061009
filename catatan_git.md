# Catatan Pertemuan 13

1. Saat berpindah ke main di Langkah 3, berkas senarai_ganda.py tetap tersimpan di riwayat cabang ganda dan belum muncul di direktori kerja main. Setelah Langkah 4 menjalankan merge --no-ff ganda ke main, commit dari cabang ganda digabungkan ke riwayat main sehingga berkas tersebut ikut tersedia.

2. Penyisipan di akhir (sisip_akhir) dan penelusuran mundur menjadi lebih cepat karena ada penunjuk ekor serta tautan sebelum pada tiap simpul. Harganya adalah kebutuhan memori tambahan untuk menyimpan referensi sebelum dan ketelitian ekstra agar pointer kepala, ekor, dan sebelum tidak terputus.

3. Memecah tiap operasi ke commit terpisah mempermudah pelacakan bug karena perubahan per commit kecil dan terfokus. Jika satu metode keliru, kita bisa langsung memeriksa perubahannya atau memperbaikinya lewat commit baru tanpa mengganggu operasi lain.
