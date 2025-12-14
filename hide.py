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

    if choice=='1': #this happens if the user chooses 1 to type to text manually
        while True: #keeps asking the user until an actual text is inputted
            text=input('Please enter the text:').strip() #gets text, removes extra spaces before or after
            if text !='': #if the text isn't empty after .strip
                break #exit loop
            print("Text can't be empty, please try again.") #print this if the text is empty
    else: #if user chose 2 to input a text file
        while True: #keeps asking till an existing and a non empty file is inputted
            txtFile=input('Please enter the text file name (.txt):').strip() #asks user for the text file, and removes spaces before and after
            try: #error handling method
                with open(txtFile, 'r', encoding='utf-8') as O: #opens the file, 'r' means read so it just reads and it is set to UTF-8 which is the  best thing to use because it includes multiple languages and has a more wide range of special characters (and emojis)
                    text=O.read().strip() #reads and strips the file 
                if text=='': #if the text in the file is empty
                    print('File is empty, please try again.') #prints a message and asks again
                else:
                    break #exit the loop if a non empty message is read
            except FileNotFoundError:
                print('File is not found, please try again')
    
    text+='#END' #delimiter, stops reading when it gets to this
    textBits=TextToBits(text)

    capacity=len(pictureBytes)-headerSize #checks how much space is in the image to conceal the data in minus the header
    if len(textBits)>capacity: #checks if bits are more than the bytes. capacity = number of bytes we can use because we hide 1 bit in 1 byte.
        print('Text is too long for the picture.')
        return

    tbitIndex=0 #starts from the first bit of the text
    for startPixel in range (headerSize, len(pictureBytes), 3): #loop that goes from a pixel to another. 3 because a colored pixel has 3 bytes BGR, this makes it start from the first byte of the pixel and skips the header ebcause we cant change it
        for bgrPos in range(3): #BGR position, we hide one bit in one  byte, this shows the code which byte we're in from the pixel
            if tbitIndex>=len(textBits): #if the text bits are all done exit the loop
                break
            i=startPixel+bgrPos #calculates the index of the byte we want. 54+0,54+1,54+2 and so on
            if i >=len(pictureBytes):
                break
            pictureBytes[i]=(pictureBytes[i] & 0b11111110)|textBits[tbitIndex] #tmain setganography part. the & (ANDed with the 0b11111110) is to change the last bit to zero, if its already zero it just outputs zero as well. 0b tells python that the number is binary. 0b11111110 keeps all the 7 bits the same and makes the last bit 0, the  the or operation inserts the secret bit. bitIndex ensures its the last bit.
            tbitIndex+=1 #next bit in the secret text
        if tbitIndex>=len(textBits): #if the whole text is hidden exit the loop
            break

    with open('encodedImage.bmp', 'wb') as O: #open the file and closes it when done, open just opens or creates a file. savves the net picture as encodedimage.bmp. wb stands for write binary, write because we're creating the file and binary because pictures are bytes so we need bianry
        O.write(pictureBytes) #writes the whole pictures bytes to the file
    print('Text hidden in encodedImage.bmp.')
