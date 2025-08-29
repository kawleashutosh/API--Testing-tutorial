import base64

from behave import *
import requests
from utilities import configuration, getAcessTokens, resources


@given("the artist id and auth token for artist")
def step_impl(context):
    """
    :type context: behave.runner.Context
    """
    context.headers = {'Authorization': 'Bearer ' + context.authToken}
    context.url = "{baseurl}{resources}".format(baseurl=configuration.readProperties().getSpotifyBaseUrl(),
                                                resources=resources.getResrcArtistByID('1dVygo6tRFXC8CSWURQJq2')
                                                )


@when("we execute get method in API")
def step_impl(context):
    """
    :type context: behave.runner.Context
    """
    context.response = requests.get(context.url, headers=context.headers)


@then("status should be {statusCode:d}")
def step_impl(context, statusCode):
    """
    :type context: behave.runner.Context
    """
    context.status_code = context.response.status_code
    print(context.status_code)
    print(context.response)
    assert context.status_code == statusCode


@given("the artist {id} and auth token for artist")
def step_impl(context, id):
    """
    :type context: behave.runner.Context
    :type id: str
    """
    # context.authToken = getAcessTokens.getspotifyToken()
    context.headers = {'Authorization': 'Bearer ' + context.authToken}
    context.url = "{baseurl}{resources}".format(baseurl=configuration.readProperties().getSpotifyBaseUrl(),
                                                resources=resources.getResrcArtistTopTracksByID(id)
                                                )


@when("we execute get method with top track resource for artist")
def step_impl(context):
    """
    :type context: behave.runner.Context
    """
    context.response = requests.get(context.url, headers=context.headers)


@given("the current user spotify url with {Refresh_token}  with {scope} to read  user profile")
def step_impl(context, Refresh_token, scope):
    AuthRequest = getAcessTokens.AcessTokens()
    context.authResponse = AuthRequest.getRefreshToken(Refresh_token)
    resource = resources.getCurrentUserProfile()
    baseUrl = configuration.readProperties().getSpotifyBaseUrl()
    context.userprofileUrl = "{}{}".format(baseUrl, resource)


@when("temporary access token is created")
def step_impl(context):
    context.accessToken = context.authResponse['access_token']
    context.accessHeaders = {"Authorization": "Bearer {}".format(context.accessToken)}
    context.user_params = {"limit": 50}


@when("current user is authenticated to spotify API")
def step_impl(context):
    context.response = requests.get(context.userprofileUrl, headers=context.accessHeaders, params=context.user_params)


@then("current user {display_name},{subscription},{follower:d} should match wih details provided")
def step_impl(context, display_name, subscription, follower):
    responseJson = context.response.json()
    responseName = responseJson['display_name']
    responseFollowers = responseJson['followers']['total']
    responseSubscription = responseJson['product']
    assert responseName == display_name
    assert responseFollowers == follower
    assert responseSubscription == subscription
