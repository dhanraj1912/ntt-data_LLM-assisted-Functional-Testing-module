Feature: User Login

  Scenario: Successful user login
    Given the user is on the login page
    When the user enters a valid username and password
    And clicks the login button
    Then the user should be redirected to the dashboard
    And see a welcome message