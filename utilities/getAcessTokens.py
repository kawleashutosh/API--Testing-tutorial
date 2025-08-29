import webbrowser
import base64
from urllib.parse import urlencode

import requests
import utilities.configuration as configuration


class AcessTokens:
    def __init__(self):
        self.config = configuration.readProperties()
        self.clientId = self.config.getSpotifyClntId()
        self.clientSecret = self.config.getSpotifyClntSecret()
        self.encodedCredentials = base64.b64encode(self.clientId.encode() + b':' + self.clientSecret.encode()
                                                   ).decode("utf-8")

    def getspotifyToken(self):
        try:

            baseUrl = self.config.getSpotifyTokenurl()
            '''
            session = requests.session()
            token = ''
            token_type = ''
            '''
            header = {"Content-Type": "application/x-www-form-urlencoded"}
            data = {'grant_type': 'client_credentials',
                    'client_id': self.clientId,
                    'client_secret': self.clientSecret,
                    }
            response = requests.post(baseUrl, headers=header, data=data)
            if response.status_code == 200:
                json_response = response.json()
                token = json_response['access_token']
                token_type = json_response['token_type']
                print("Success in generating token for spotify authentication")
                return token
            else:
                print("Error generating spotify token, response code generated {}".format(response.status_code))
        except Exception as error:
            print("Error occurred while generating token for spotify authentication. Error details {}".format(error))
            return None

    def getAuthCode(self, scope="user-read-private"):
        # "user-read-private user-library-read"
        authUrl = self.config.getSpotifyAuthUrl()
        auth_headers = {
            "client_id": self.clientId,
            "response_type": "code",
            "redirect_uri": "http://localhost:7777/callback",
            "scope": scope
        }

        webbrowser.open(authUrl + urlencode(auth_headers))

    def getAuthToken(self, authCode):
        tokenHeaders = {"Authorization": "Basic " + self.encodedCredentials,
                        "Content-Type": "application/x-www-form-urlencoded"
                        }
        tokenBody = {"grant_type": "authorization_code",
                     "code": authCode,
                     "redirect_uri": "http://localhost:7777/callback"
                     }
        tokenResponse = requests.post(url=self.config.getSpotifyTokenurl(), headers=tokenHeaders, data=tokenBody)
        print(tokenResponse)
        if tokenResponse.status_code == 200:
            return tokenResponse.json()

    def getRefreshToken(self, refresh_token):

        tokenBody = {"grant_type": "refresh_token",
                     "refresh_token": refresh_token,
                     "client_id": self.clientId
                     }
        tokenHeaders = {"Content-Type": "application/x-www-form-urlencoded",
                        "Authorization": "Basic " + self.encodedCredentials,
                        }
        rtokenResponse = requests.post(url=self.config.getSpotifyTokenurl(), headers=tokenHeaders, data=tokenBody)
        print(rtokenResponse.status_code)
        print(rtokenResponse.json())
        if rtokenResponse.status_code == 200:
            return rtokenResponse.json()



