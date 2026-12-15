listkota = [ 'jakarta', 'dubai', 'doha', 'telaviv', 'yerusalem']

kotayangdicari = input('ketik nama kota yang kamu cari: ')

for i, kota in enumerate(listkota):
  # kita ubah katanya ke lowercase agar
  # menjadi case insensitive
  if kota.lower() == kotayangdicari.lower():
    print('kota yang anda cari berada pada indeks', i)
    break
  else:
    print('kotanya gaada di list lol')
    break