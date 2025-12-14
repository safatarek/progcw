from hide import hideText #calls the functions from hide.py and reveal.py
from reveal import revealText

def maincalling():
    while True:
        choice=input('Please choose hide or reveal:').strip().lower() #strip removes extra spaces,lower converts any upper case to lower so there wont be any errors
        if choice=='hide': #if user chooses hide the hidetext function executes
            hideText()
            break
        elif choice=='reveal':#if user chooses reveal the revealtext function executes
            revealText()
            break
        else: #if the user inputs anything other than hide or reveal this prints out
            print('Please only type hide or eveal, try again.')

if __name__=='__main__': #python built in to ensure this runs
    maincalling()
