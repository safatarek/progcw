headerSize=54 #standard size of a BMP header

def TextToBits(text):
    bits=[] #empty list to store the bits in
    for chrctr in text:
        byte=format(ord(chrctr),'08b') #converts from characters to decimal number in ASCII, then converts into an 8 bit binary string and pads with zeros
        for d in byte: #for each digit in the byte
            bits.append(int(d)) #converts the byte strings into actual integers then adds them to the 'bits' list
    return bits
