Feature: Products API
  Scenario: List all products
    Given the database has 3 products
    When I GET "/products/"
    Then the response status should be 200
