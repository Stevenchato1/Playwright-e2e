@playwright @categorias
Feature: Navegación por categorías (Playwright)

  @smoke
  Scenario: Filtrar productos por la categoría Laptops
    Given el usuario se encuentra en la página principal
    When selecciona la categoría "Laptops"
    Then el listado muestra al menos un producto
