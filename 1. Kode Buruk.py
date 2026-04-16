def p(data):
    # fungsi ini buat hitung harga total produk
    t = 0
    for i in data:
        # diskon 10% jika harga > 100
        if i['harga'] > 100:
            t += i['harga'] * 0.9
        else:
            t += i['harga']
    
    # print hasil
    print("Total: " + str(t))
    return t

# contoh penggunaan
l = [{'nama': 'Buku', 'harga': 120}, {'nama': 'Pena', 'harga': 50}]
p(l)