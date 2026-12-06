#Calderon

class Playlist:
    def __init__(self, name="My Playlist"):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)
        print(f"Added: {song}")

    def getByTitle(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None

    def getByArtist(self, artist):
        result = []
        for song in self.songs:
            if song.artist.lower() == artist.lower():
                result.append(song)
        return result

    def getAll(self):
        return self.songs

    def removeByTitle(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                self.songs.remove(song)
                return True
        return False

    def count(self):
        return len(self.songs)


playlist = Playlist()

class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
    def __str__(self):
        return f"{self.title} by {self.artist}"

while True: 
    ask = input("\nWould you like to add, get, getall, remove, or exit the program?").lower()

    if ask == "add":
        Title = input("Enter song title:")
        Artist = input("Enter artist name:")
        song = Song(Title, Artist)
        playlist.add(song)

    elif ask == "get":
        find = input("Are you searching for a song or artist?").lower()
        if find == "song":
            findS = input("Enter song title:")
            foundS = playlist.getByTitle(findS)
            print(foundS)
        
        elif find == "artist":
            findA = input("Enter artist name:")
            foundA = playlist.getByArtist(findA)
            print(f"{len(foundA)} songs:")
            for song in foundA:
                    print(song)
        
        else:
            print("Please enter a valid command.")
        

    elif ask == "getall":
        print("List of songs in playlist:")
        allS = playlist.getAll()
        for s in allS:
            print(s)

    elif ask == "remove":
        remove = input("Enter song name to remove:")
        playlist.removeByTitle(remove)
        print(f"Removed {remove}.")
 
    elif ask == "exit":
        print("Goodbye!")
        exit()
    
    else:
        print("Please enter a valid command.")

