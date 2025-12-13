headerSize=54

def TextToBits(text):
    bits=[]
    for chrctr in text:
        byte=format(ord(chrctr),'08b')
        for d in byte:
            bits.append(int(d))
    return bits
