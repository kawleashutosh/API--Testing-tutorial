# Created by lenovo at 20-06-2024

Feature: Get and update the details of current spotify user profile
  # This feature will help in extract and update information of current user profile in spotify

  Scenario Outline: get the spotify current user profile details.
    Given the current user spotify url with <Refresh_token>  with <scope> to read  user profile
    When  temporary access token is created
          And current user is authenticated to spotify API
    Then  status should be 200
          And  current user <display_name>,<subscription>,<follower> should match wih details provided
    Examples:
      | Refresh_token |display_name|subscription|follower|scope
      |AQAtS4wMhOLNx7yusgTolROziM9-JfFbCdqIba4CW5eDizMyXCbMjNLxD-H2vUkEbX63R4XysBqunUir24lifFGI1S-TCDlDbZfXhYhSq0HrY7kDdXKkN7YlzhXtX9ECXpc|Ashutosh|free|0|user-library-read user-follow-read user-read-private