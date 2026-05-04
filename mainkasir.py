from kasir import Produk, Keranjang

p1 = Produk("kopi", 25000, 7)
p2 = Produk("susu UHT", 18000, 7)
p3 = Produk("keyboard gaming", 250000, 7)  

keranjang = Keranjang()

keranjang.tambah_produk(p1, 2)
keranjang.tambah_produk(p2, 3)
keranjang.tambah_produk(p3, 1)

keranjang.hapus_produk(p2, 1)
keranjang.cetak_struk(member=True)
keranjang.bayar(500000, member=True)
p1.jenis = "minuman"
print(f"Jenis: {p1.jenis}")