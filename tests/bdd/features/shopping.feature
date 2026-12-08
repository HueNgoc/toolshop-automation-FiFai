Feature: Shopping Cart

  As a customer
  I want to add products to my cart
  So that I can verify the cart prices and total

  Scenario Outline: Add a product and verify cart calculations
    Given I am on the home page
    When I search for "<keyword>"
    And I open the product "<product>"
    And I add it to the cart with quantity <quantity>
    And I open the cart
    Then the cart contains "<product>" with quantity <quantity>
    And the line price equals the unit price times <quantity>
    And the cart total equals the sum of the line prices

    Examples:
      | keyword | product            | quantity |
      | pliers  | Combination Pliers | 2        |
      | hammer  | Claw Hammer        | 3        |
