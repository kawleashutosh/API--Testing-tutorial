def getResrcArtistByID(Id):
    return "artists/{}".format(Id)


def getResrcArtistTopTracksByID(Id):
    return "artists/{}/top-tracks".format(Id)


def getCurrentUserProfile():
    return "me"
