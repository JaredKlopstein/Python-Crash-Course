def make_album(artist_name,album_title):
    album = {'artist' : artist_name,'album' : album_title}
    return album

#album = make_album('metallica' , 'fade to black')
#print(album)
#album = make_album('chevelle' , 'RED')
#print(album)
#album = make_album('Seether' , 'alallala')
#print(album)

while True:
    print("\nTell me the artist and album")
    print("Enter q to quit at any time ")

    artist = input("Artist Name: ")
    if artist == 'q':
        break
    title = input("Album Name: ")
    if title == 'q':
        break
    
    formatted_album = make_album(artist,title)
    print(formatted_album)