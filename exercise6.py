#ask the user to input the duration of their song in seconds

#use a try-except block to handle cases where the user enters non-numeric values
class InvalidLength(Exception):
    pass

try:
    song_length = int(input("What is the length of your song in seconds?: "))
    if song_length < 0:
        raise InvalidLength
    song_length_min = song_length / 60 
    print(song_length_min)
except:
    print("Error! Invalid number entered")

#if the input is invalid, show a descriptive error message

#define a custom exception called InvalidLength for invalid song length

#raise your custom exception if the song length is a negative number

#if the user has entered a valid song length, calculate this length into minutes and display the result to the user