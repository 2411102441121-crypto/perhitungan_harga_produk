def hitung_total_harga(daftar_produk):
    """Menghitung total harga dengan diskon 10% untuk produk > 100"""
    total = 0
    BATAS_HARGA_DISKON = 100
    PERSENTASE_DISKON = 0.1
    
    for produk in daftar_produk:
        harga = produk['harga']
        
        if harga > BATAS_HARGA_DISKON:
            harga -= harga * PERSENTASE_DISKON
            
        total += harga
    
    return total

# Penggunaan yang lebih jelas
daftar_barang = [{'nama': 'Buku', 'harga': 120}, {'nama': 'Pena', 'harga': 50}]
total_harga = hitung_total_harga(daftar_barang)
print(f"Total: {total_harga}")