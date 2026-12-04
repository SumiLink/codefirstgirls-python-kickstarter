#ask the user to input how many songs they would like to add to their playlist

#store this information in a variable called playlist_length
playlist_length = int(input("How many songs would you like to add to your playlist?"))

#using a for loop, prompt the user to input the duration of each song on their playlist
song_durations = []

for song in range(playlist_length):
    duration = input(f"What is the duration of your song {song + 1} ?")
    song_durations.append(duration)

#store the duration of each song in a list called song_durations and print this to the console

print (song_durations)
