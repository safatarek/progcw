headerSize=54 #standard size of a BMP header

def TextToBits(text):
    bits=[] #empty list to store the bits in
    for chrctr in text:
        byte=format(ord(chrctr),'08b') #converts from characters to decimal number in ASCII, then converts into an 8 bit binary string and pads with zeros
        for d in byte: #for each digit in the byte
            bits.append(int(d)) #converts the byte strings into actual integers then adds them to the 'bits' list
    return bits

def bmpPic(fileBytes): #this verifies if the file inputted is a BMP file
    if len(fileBytes) <2: #because if the file is less than 2 bytes it can never be BMP, this is just a safety check to make sure that no errors are able to happen
        return False
    if fileBytes[0:2]==b'BM': #gets the first 2 bytes, makes sure they are equal to the letter B and the letter M in raw bytes because thats what all BMP files start with, 
        return True
    else:
        return False

def grayscaleBMP(fileBytes):
    if len(fileBytes) <30: #safety check, verifies the file is long enough to include the header needed, and the bpp (bits per pixel) is located in byte 28 & 29 in any BMP file.
        return False
    bpP=int.from_bytes(fileBytes[28:30], byteorder='little') #bpp specifies the color depth of the picture. int.from_bytes converts raw bytes to a number. 'little' because BMP files write multibyte numbers in little endian order which saves the least significant byte first
    return bpP==8 #8 bits=grayscale

def hideText():
    while True:
        pictureName=input('Please enter the BMP file name').strip()
        try:
            with open(pictureName, 'rb') as O:
                pictureBytes=bytearray(O.read())
            break
        except FileNotFoundError:
            print('File is not found, please try again.')
    if not bmpPic(pictureBytes):
        print('Only BMP files allowed.')
