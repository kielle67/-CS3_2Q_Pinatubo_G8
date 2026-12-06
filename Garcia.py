# Garcia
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
