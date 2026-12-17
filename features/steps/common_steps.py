"""Shared Gherkin steps.

Each step delegates to context.app, which is SeleniumApp or PlaywrightApp,
chosen per scenario by its tag in environment.py. The step text is the same
for both tools, so the features read the same regardless of the engine.
"""
from behave import given, then, when

from config import require_credentials


def _add_product(context, product: str):
    message = context.app.add_product_to_cart(product)
    assert "Product added" in message, f"Unexpected alert after adding '{product}': {message}"


@given("el usuario se encuentra en la página principal")
def step_open_home(context):
    context.app.open_home()


@given("el usuario ha iniciado sesión")
def step_logged_in(context):
    user, password = require_credentials()
    context.app.open_home()
    context.app.login(user, password)


@when("inicia sesión con credenciales válidas")
def step_login(context):
    user, password = require_credentials()
    context.app.login(user, password)


@then("la barra de navegación muestra el mensaje de bienvenida con su usuario")
def step_welcome_shown(context):
    user, _ = require_credentials()
    welcome = context.app.welcome_text()
    assert user in welcome, f"Welcome text was '{welcome}', expected it to contain '{user}'"


@when('selecciona la categoría "{category}"')
def step_select_category(context, category):
    context.app.select_category(category)


@then("el listado muestra al menos un producto")
def step_products_listed(context):
    count = context.app.product_count()
    assert count > 0, "No products were listed after selecting the category"


@when('agrega el producto "{product}" al carrito')
def step_add_to_cart(context, product):
    _add_product(context, product)


@given('tiene el producto "{product}" en el carrito')
def step_product_in_cart(context, product):
    _add_product(context, product)


@then('el carrito contiene el producto "{product}"')
def step_cart_contains(context, product):
    context.app.open_cart()
    assert context.app.cart_contains(product), f"'{product}' was not found in the cart"


@when('elimina el producto "{product}" del carrito')
def step_remove_from_cart(context, product):
    context.app.open_cart()
    context.app.remove_product(product)


@then('el carrito ya no contiene el producto "{product}"')
def step_cart_not_contains(context, product):
    assert not context.app.cart_contains(product, timeout_seconds=2), (
        f"'{product}' is still in the cart after removing it"
    )
