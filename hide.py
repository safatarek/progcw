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
    while True: #infinite loop that asks the user about the file name, if the user enters a wrong file it doesnt crash it just asks again
        pictureName=input('Please enter the BMP file name').strip() #asks the user to input the files name. strip removes spaces from the beginning or the end of what the user wrote to avoid any fails
        try: #error handling method. stops python from crashing right away if an error happens, it just goes to except if that happens
            with open(pictureName, 'rb') as O: #'with' closes the files automatically when done even if an error happens. 'open' just opens the file. 'rb' means read binary, it reads raw bytes. 
                pictureBytes=bytearray(O.read()) #bytearray changes bytes to be mutable and allows the code to edit the LSB. '.read' reads the full open file as raw bytes
            break #exit while loop if the file opens successfully
        except FileNotFoundError: #if the file is not found, an error message is displayed
            print('File is not found, please try again.')
    if not bmpPic(pictureBytes): #calls the function, and an error message if the file is not BMP and stops the proccess, but asks again
        print('Only BMP files allowed.')
        return

    while True: #asking the user what way they want to input the text
        choice=input('Choose 1 to type a text or 2 to get it from a text file:').strip() #removes spaces from beginning and the end to avoid crashes
        if choice in ('1', '2'): #list of the options available. #'in' ensures that the number is inside the list.
            break #exit while loop if 1 or 2 is inputted
        print('Please only enter either 1 or 2.') #displays if the user inputs anything other than 1 or 2

    if choice=='1':
        while True:
            text=input('Please enter the text:').strip()
            if text !='':
                break
            print("Text can't be empty, please try again.")
    else:
        while True:
            txtFile=input('Please enter the text file name (.txt):').strip()
            try:
                with open(txtFile, 'r', encoding='utf-8') as O:
                    text=O.read().strip()
                if text=='':
                    print('File is empty, please try again.')
                else:
                    break
            except FileNotFoundError:
                print('File is not found, please try again')
    