# Prédiction de ventes (Favorita)

Prévision des ventes quotidiennes d'un magasin pour une famille de produits.

## Liens

- **Documentation de l'API (Swagger)** : https://sales-prediction-xtuh.onrender.com/docs
- **Démo Hugging Face** : https://jaosoa-sales-prediction.hf.space/
## Pipeline

```mermaid
flowchart TD
    N[Notebook : entraînement] --> D[(DagsHub / DVC : data, processed, models)]
    N --> G[GitHub : code et fichiers .dvc]
    D --> C[CICD.yml : tests]
    G --> C
    C --> R[API FastAPI sur Render]
    C --> H[deploy-hf.yml]
    D --> H
    H --> S[Interface Gradio sur Hugging Face]
```

## Endpoint de prédiction

`POST /predict`

| Champ | Description |
|---|---|
| `store_nbr` | Numéro du magasin |
| `family` | Famille de produits (liste dans `GET /options`) |
| `date_debut` | Premier jour à prédire (AAAA-MM-JJ) |
| `nb_jours` | Nombre de jours à prédire |
| `historique` | Liste de ventes passées `{"date", "sales"}` |
| `promotions` | Facultatif : articles en promotion, une valeur par jour |

Un exemple complet est disponible dans [`exemples/data.json`](exemples/data.json) :

```bash
curl -X POST https://sales-prediction-xtuh.onrender.com/predict \
  -H "Content-Type: application/json" \
  -d @exemples/data.json
```

## Structure

```
app/                  # API FastAPI (routes, validation, prévision)
notebooks/            # préparation des données et entraînement
tests/                # tests pytest
exemples/data.json    # exemple de requête
gradio_app.py         # interface Gradio (Hugging Face)
data.dvc, models.dvc, processed.dvc   # suivis par DVC
.github/workflows/    # CICD.yml et deploy-hf.yml
```

## Lancer en local

Avec Python 3.13 et un accès au dépôt DagsHub configuré :

```bash
pip install -r requirements.dev.txt
dvc pull
uvicorn app.main:app --reload     # http://127.0.0.1:8000/docs
pytest tests/ -v
```