from utilities import getAcessTokens


def before_feature(context, feature):
    accessToken = getAcessTokens.AcessTokens()
    context.authToken = accessToken.getspotifyToken()
