@playwright @carrito
Feature: Eliminar producto del carrito (Playwright)

  Scenario: Eliminar un producto previamente agregado al carrito
    Given el usuario ha iniciado sesión
    And tiene el producto "Samsung galaxy s6" en el carrito
    When elimina el producto "Samsung galaxy s6" del carrito
    Then el carrito ya no contiene el producto "Samsung galaxy s6"
