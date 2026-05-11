from selenium import webdriver
from utils.logger import setup_logger
from utils.screenshots import take_screenshot
from tests.test_tp3 import (
    test_login_success,
    test_login_failed,
    test_add_to_cart,
    test_full_purchase,
    test_logout,
)

SCENARIOS = [
    ("Scenario 1 - Connexion reussie",       test_login_success),
    ("Scenario 2 - Connexion refusee",        test_login_failed),
    ("Scenario 3 - Ajout au panier",          test_add_to_cart),
    ("Scenario 4 - Parcours achat complet",   test_full_purchase),
    ("Scenario 5 - Deconnexion",              test_logout),
]

logger = setup_logger()

print("=" * 60)
print("  TP3 - Tests fonctionnels Sauce Demo")
print("=" * 60)

results = {}

for name, func in SCENARIOS:
    logger.info("")
    logger.info("=" * 50)
    logger.info(f"DEBUT : {name}")
    logger.info("=" * 50)

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        func(driver, logger)
        results[name] = "PASS"
        logger.info(f"FIN   : {name} -> PASS")
    except AssertionError as e:
        results[name] = "FAIL"
        logger.error(f"Assertion echouee : {e}")
        f = take_screenshot(driver, f"fail_{name.replace(' ', '_').lower()}")
        logger.info(f"Screenshot : {f}")
    except Exception as e:
        import traceback
        results[name] = "ERROR"
        logger.error(f"Erreur inattendue : {e}")
        logger.error(traceback.format_exc())
        f = take_screenshot(driver, f"error_{name.replace(' ', '_').lower()}")
        logger.info(f"Screenshot : {f}")
    finally:
        driver.quit()

# Rapport de synthese
print()
print("=" * 60)
print("  SYNTHESE")
print("=" * 60)
all_pass = True
for name, status in results.items():
    icon = "OK" if status == "PASS" else "KO"
    print(f"  [{icon}] {name}")
    logger.info(f"[{icon}] {name}")
    if status != "PASS":
        all_pass = False

print("=" * 60)
if all_pass:
    print("  TOUS LES SCENARIOS SONT PASSES !")
else:
    print("  CERTAINS SCENARIOS ONT ECHOUE.")
print("=" * 60)
