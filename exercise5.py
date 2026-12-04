import requests
#write a function called get_song that asks the user to input a song title along with the artists name, using two input prompts
def get_song():
    song_title = input("Please enter the song title: ")
    artist = input("Please enter the artist's name: ")
    return [song_title, artist]

#write another function called get_lyrics that makes a http GET request and prints the response to the end point
#https://api.lyrics.ovh/v1/{artist}/{title}

def get_lyrics(artist, title):
    response = requests.get(f"https://api.lyrics.ovh/v1/{artist}/{title}")
    print(response.json().keys())
    print(response.status_code)


#combine these two functions into a main function called get_song, then calls get_lyrics with the information the user entered
def main():
    song_info = get_song()
    artist = song_info[1]
    title = song_info[0]
    get_lyrics(artist, title)

main()