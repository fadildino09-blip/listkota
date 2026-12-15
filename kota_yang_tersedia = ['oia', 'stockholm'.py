kota_yang_tersedia = ['oia', 'stockholm', 'london']
kota_yang_dicari = input('masukkan nama kota dalam huruf kecil: ')

if (kota_yang_dicari in kota_yang_tersedia):
    print('kota yang anda cari tersedia!')
else:
    print('kota yang anda cari tidak tersedia!')