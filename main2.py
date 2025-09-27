line = 60
symbols = 1000

half_symbols = line * symbols
all_symbols = half_symbols * 2

bits = all_symbols / 33
bytes = bits / 8
print(bytes ,"байт")
