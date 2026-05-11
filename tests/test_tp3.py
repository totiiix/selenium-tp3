from pages import LoginPage, InventoryPage, CartPage, CheckoutPage, CheckoutCompletePage
from utils.screenshots import take_screenshot

STANDARD_USER   = "standard_user"
LOCKED_USER     = "locked_out_user"
PASSWORD        = "secret_sauce"
PRODUCT         = "Sauce Labs Backpack"
CUSTOMER        = {"first": "John", "last": "Doe", "postal": "59000"}


def _check(condition, message, logger):
    assert condition, message
    logger.info(f"  OK : {message}")


# ---------------------------------------------------------------------------
# Scenario 1 — Connexion reussie
# ---------------------------------------------------------------------------
def test_login_success(driver, logger):
    page = LoginPage(driver)
    page.open()
    page.login(STANDARD_USER, PASSWORD)

    inventory = InventoryPage(driver)
    _check(inventory.is_on_inventory_page(), "Redirection vers la page inventaire", logger)
    _check(inventory.get_title() == "Products", "Titre 'Products' visible", logger)


# ---------------------------------------------------------------------------
# Scenario 2 — Connexion refusee
# ---------------------------------------------------------------------------
def test_login_failed(driver, logger):
    page = LoginPage(driver)
    page.open()
    page.login(LOCKED_USER, PASSWORD)

    _check(page.is_error_displayed(), "Message d'erreur affiche", logger)
    error = page.get_error_message()
    _check("locked out" in error.lower(), f"Message contient 'locked out' : '{error}'", logger)
    _check(page.is_on_login_page(), "L'utilisateur reste sur la page de login", logger)


# ---------------------------------------------------------------------------
# Scenario 3 — Ajout au panier
# ---------------------------------------------------------------------------
def test_add_to_cart(driver, logger):
    login = LoginPage(driver)
    login.open()
    login.login(STANDARD_USER, PASSWORD)

    inventory = InventoryPage(driver)
    price = inventory.get_product_price(PRODUCT)
    logger.info(f"Prix de '{PRODUCT}' : {price}")

    inventory.add_to_cart(PRODUCT)
    _check(inventory.is_product_in_cart(PRODUCT), "Bouton passe a 'Remove'", logger)
    _check(inventory.get_cart_badge_count() == 1, "Icone panier affiche 1", logger)

    screenshot = take_screenshot(driver, "scenario3_produit_ajoute")
    logger.info(f"Screenshot : {screenshot}")

    inventory.go_to_cart()
    cart = CartPage(driver)
    _check(cart.is_product_present(PRODUCT), f"'{PRODUCT}' present dans le panier", logger)

    cart_price = cart.get_item_price(PRODUCT)
    _check(cart_price == price, f"Prix panier ({cart_price}) == prix inventaire ({price})", logger)


# ---------------------------------------------------------------------------
# Scenario 4 — Parcours d'achat complet
# ---------------------------------------------------------------------------
def test_full_purchase(driver, logger):
    login = LoginPage(driver)
    login.open()
    login.login(STANDARD_USER, PASSWORD)

    inventory = InventoryPage(driver)
    product_price = inventory.get_product_price(PRODUCT)
    inventory.add_to_cart(PRODUCT)
    inventory.go_to_cart()

    cart = CartPage(driver)
    _check(cart.is_product_present(PRODUCT), f"'{PRODUCT}' dans le panier", logger)
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_info(CUSTOMER["first"], CUSTOMER["last"], CUSTOMER["postal"])
    checkout.click_continue()

    item_names = checkout.get_overview_item_names()
    _check(PRODUCT in item_names, f"'{PRODUCT}' dans le recapitulatif", logger)

    overview_price = checkout.get_overview_item_price()
    _check(overview_price == product_price, f"Prix recapitulatif ({overview_price}) == prix produit ({product_price})", logger)

    subtotal = checkout.get_subtotal()
    tax = checkout.get_tax()
    total = checkout.get_total()
    _check(product_price in subtotal, f"Sous-total contient le prix : '{subtotal}'", logger)
    _check(len(tax) > 0, f"Taxe affichee : '{tax}'", logger)
    _check(len(total) > 0, f"Total affiche : '{total}'", logger)
    logger.info(f"  {subtotal} | {tax} | {total}")

    checkout.click_finish()

    complete = CheckoutCompletePage(driver)
    confirmation = complete.get_confirmation_message()
    _check(confirmation == "Thank you for your order!", f"Message confirmation : '{confirmation}'", logger)

    screenshot = take_screenshot(driver, "scenario4_commande_confirmee")
    logger.info(f"Screenshot : {screenshot}")


# ---------------------------------------------------------------------------
# Scenario 5 — Deconnexion
# ---------------------------------------------------------------------------
def test_logout(driver, logger):
    login = LoginPage(driver)
    login.open()
    login.login(STANDARD_USER, PASSWORD)

    inventory = InventoryPage(driver)
    inventory.logout()

    _check(login.is_on_login_page(), "Retour sur la page de login apres deconnexion", logger)
