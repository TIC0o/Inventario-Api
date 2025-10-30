
Feature: Gestión de productos de inventario
  Como analista
  Quiero gestionar productos
  Para mantener actualizado el inventario

  Scenario Outline: Crear producto y verificar en listado
    Given un API limpio
    When creo un producto con nombre "<nombre>", precio <precio> y stock <stock>
    Then el listado debe contener un producto llamado "<nombre>"

    Examples:
      | nombre     | precio | stock |
      | Lapicero   | 1.20   | 10    |
      | Cuaderno   | 3.50   | 5     |
