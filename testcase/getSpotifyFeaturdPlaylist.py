import requests
from utilities import configuration
from utilities import getAcessTokens


def getArtistDetails(artistId, authToken):
    try:
        header = {"Authorization": "Bearer {}".format(authToken)}
        baseUrl = configuration.readProperties().getSpotifyBaseUrl()
        resource = "artists/{}".format(artistId)  # arijit singh
        # endpoint = 'https://api.spotify.com/v1/artists/5rQoBDKFnd1n6BkdbgVaRL'  # guru Randhawa
        # endpoint2 = "{}{}".format(baseUrl, resource)
        endpoint3 = "{}{}".format(baseUrl, resource)  # 1dVygo6tRFXC8CSWURQJq2--SonuNigam
        response = requests.get(url=endpoint3, headers=header)
        if response.status_code == 200:
            print("success while fetching artist details with provided id {}".format(artistId))
            return response.text
        else:
            print("Failure request with authentication or broken url status code recieved {}"
                  .format(response.status_code))
    except Exception as e:
        print("Error occurred while fetching artist details, error details {} , {} ".format(e,
                                                                                            e.with_traceback()
                                                                                            )
              )
        return None


def getArtistTopTracks(artistId, authToken):
    try:
        header = {"Authorization": "Bearer {}".format(authToken)}
        resource = "artists/{id}/top-tracks".format(id=artistId)
        url = configuration.readProperties().getSpotifyBaseUrl()
        endpoint = "{baseurl}{resource}".format(baseurl=url,
                                                resource=resource)
        response = requests.get(url=endpoint, headers=header)
        if response.status_code == 200:
            print("success while fetching artist details with provided id {}".format(artistId))
            print(response.text)
        else:
            print("Failure request with authentication or broken url status code recieved {}"
                  .format(response.status_code)
                  )
    except Exception as e:
        print("Error occurred while fetching artist details, error details {} , {} ".format(e,
                                                                                            e.with_traceback()
                                                                                            )
              )
        return None


if __name__ == "__main__":
    authToken = getAcessTokens.getspotifyToken()
    artistId = "1dVygo6tRFXC8CSWURQJq2"
    getArtistTopTracks(artistId, authToken)
