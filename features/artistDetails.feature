# Created by lenovo at 16-06-2024
Feature: Get details and top tracks for artist from spotify API
  # Feature will fetch the details for particular artist given via id  from spotify app.
  @artist
  Scenario: Get details of artist  from spotify API
    Given the artist id and auth token for artist
    When  we execute get method in API
    Then  status should be 200
  @tracks
  Scenario Outline: Verify the top tracks of artist from spotify API
    Given the artist <id> and auth token for artist
    When  we execute get method with top track resource for artist
    Then  status should be 200
    Examples:
      |id|
      |1dVygo6tRFXC8CSWURQJq2|
      |5rQoBDKFnd1n6BkdbgVaRL|
      |1dVygo6tRFXC8CSWURQJq2|
