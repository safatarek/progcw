headerSize=54 #standard BMP header size 
from hide import bmpPic, grayscaleBMP #impoerted from hide because theyre the same functions

def revealText():
    while True:
        pictureName=input('Please enter BMP picture.').strip() #removes spaces in the start or the end
        try: #error handling
            with open(pictureName, 'rb') as O: #rb means read binary, it just reads the file in raw bytes
                pictureBytes=O.read() #reads the whole file
            break
        except FileNotFoundError:
            print('File not found. Please try again.')

    if not bmpPic(pictureBytes):
        print('Only BMP allowed.')
        return

    tbits=[] #gets the last bit of each byte and saves them here
    for startPixel in range(headerSize, len(pictureBytes), 3): #almost the same as the hiding process
        for bgrPos in range(3): #inside the pixel (3 bytes)
            i=startPixel+bgrPos
            if i >=len(pictureBytes):
                break #stops when the file finishes
            tbits.append(pictureBytes[i] & 1) #most important line, python sees 1 as 00000001 and it is ANDed with the picture's byte, so the first 7 are destroyed andd the 8th is the secret bit after the ANDing and is appended to the bits list.
