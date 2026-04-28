import sys

#shift system argument
shift = int(sys.argv[1])
full_cipher = ""

# read from stdin 
for line in sys.stdin:
    for char in line:
        if char.isalpha():
            # convert characters to uppercase
            char = char.upper()
            # shift between a - z 
            shifted_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            full_cipher += shifted_char

# print in blocks of 5 letters, 10 blocks per line
block_count = 0
for i in range(0, len(full_cipher), 5):
    print(full_cipher[i:i+5], end=" ")
    block_count += 1
    
    # start a new line after 10 blocks
    if block_count == 10:
        print()
        block_count = 0

# final newline if the last line wasn't full
if block_count != 0:
    print()