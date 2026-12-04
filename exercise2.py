#create two variables to store the title and artist of a song

song = "genesis"
artist = "grimes"

#create an formatted string to display the message 
message = f"My favourite song is {song.title()} by the artist {artist.title()}"

print(message)

#create a list called playlist that contains 3 song titles of your choice

playlist = ["Genesis", "4am", "Violence"]
print(playlist)

mymessage = f"my favourite songs are {playlist} by {artist.title()}"
print(mymessage)

#add a new song to the playlist using .extend

playlist.extend(["Oblivion"])
print(playlist)