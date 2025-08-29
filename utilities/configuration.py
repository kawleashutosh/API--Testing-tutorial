import configparser


class readProperties:
    def __init__(self):
        self.config = configparser.ConfigParser()
        self.config.read('C:\\Users\\lenovo\\PycharmProjects\\APIAutomation\\utilities\\properties.ini')

    def getConfig(self):
        return self.config

    def strBaseUrl(self):
        return self.config['API']['endpoint']

    def getSpotifyTokenurl(self):
        return self.config['API']['spotify_token']

    def getSpotifyBaseUrl(self):
        return self.config['API']['spotify_endpoint']

    def getSpotifyClntId(self):
        return self.config['spotify_secrets']['clientId']

    def getSpotifyClntSecret(self):
        return self.config['spotify_secrets']['clientSecret']

    def getSpotifyAuthUrl(self):
        return self.config['API']['spotify_auth_request']
