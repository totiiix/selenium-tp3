# TP3 — Tests fonctionnels e-commerce avec Selenium

Automatisation de tests fonctionnels sur [Sauce Demo](https://www.saucedemo.com/) avec Python + Selenium et le pattern **Page Object Model (POM)**.

## Objectif

Couvrir les principaux parcours utilisateur d'un site e-commerce de démonstration :
connexion, navigation catalogue, gestion du panier, tunnel d'achat et déconnexion.

## Site testé

`https://www.saucedemo.com/`

## Scénarios automatisés

| # | Scénario | Utilisateur |
|---|----------|-------------|
| 1 | Connexion réussie | `standard_user` |
| 2 | Connexion refusée | `locked_out_user` |
| 3 | Ajout d'un produit au panier + vérification prix | `standard_user` |
| 4 | Parcours d'achat complet (panier → checkout → confirmation) | `standard_user` |
| 5 | Déconnexion via menu burger | `standard_user` |

## Prérequis

- Python 3.9+
- Google Chrome + ChromeDriver compatible (dans le `PATH`)

## Installation

```bash
pip install -r requirements.txt
```

## Lancement

```bash
python main.py
```

Le script exécute les 5 scénarios indépendamment et affiche une synthèse PASS/FAIL.  
Les logs sont écrits dans `logs/tp3_results.log`.  
Les captures d'écran (succès scénarios 3 & 4, erreurs) sont sauvegardées dans `screenshots/`.

## Structure

```
tp3/
├── pages/
│   ├── __init__.py
│   ├── base_page.py               # BasePage : méthodes wait communes
│   ├── login_page.py
│   ├── inventory_page.py          # Catalogue produits
│   ├── cart_page.py
│   ├── checkout_page.py           # Etape 1 (form) + Etape 2 (recap)
│   └── checkout_complete_page.py  # Page de confirmation
├── tests/
│   └── test_tp3.py                # 5 fonctions de test
├── utils/
│   ├── logger.py                  # Configuration du logger
│   └── screenshots.py             # Utilitaire de capture
├── logs/                          # Fichiers de log (gitignorés)
├── screenshots/                   # Captures d'écran (gitignorées)
├── main.py                        # Runner avec synthese PASS/FAIL
├── requirements.txt
└── .gitignore
```
