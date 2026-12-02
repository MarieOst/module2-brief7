# Datamart Niveau de Pauvreté des Ménages

Datamart analytique pour analyser et prédire les niveaux de pauvreté des ménages en fonction de leurs caractéristiques socio-démographiques, de logement et d'équipement.

## 📊 Architecture

Le projet utilise une **architecture en schéma en étoile** (star schema) avec une table de faits centralisée et 5 dimensions :

```
                    dim_equipement
                          ↓
dim_chef_foyer ← fact_niveau_pauvrete → dim_logement
                          ↑
                    dim_composition
                          ↓
                   dim_localisation
```

### Tables

- **fact_niveau_pauvrete** : Table de faits contenant les mesures (niveau_pauvrete, loyer_mensuel, loyer_manquant, niveau_education_moyen) et les clés étrangères vers les 5 dimensions
- **dim_composition** : Caractéristiques du ménage (taille, nombre d'enfants, adultes, taux de dépendance, éducation)
- **dim_chef_foyer** : Données du chef de ménage (âge, sexe, éducation, handicap, état civil)
- **dim_logement** : Caractéristiques du habitat (nombre chambres/pièces, type de toilettes, matériaux, surpopulation)
- **dim_equipement** : Équipements disponibles (tablettes, téléphones, ordinateurs, TV, réfrigérateur)
- **dim_localisation** : Localisation géographique (région, zone)

### Identifiants

Chaque table de dimension possède un identifiant unique (`id_*`) généré automatiquement pour normaliser les données et éviter les redondances.

## 🛠️ Installation

### Prérequis

- Python 3.10+
- PostgreSQL 14+ avec un utilisateur configuré
- `uv` (gestionnaire de dépendances Python)

### Setup

1. **Cloner le repository**
   ```bash
   git clone <repo-url>
   cd module2-brief7
   ```

2. **Créer l'environnement virtuel et installer les dépendances**
   ```bash
   uv sync
   ```

3. **Configurer la connexion PostgreSQL**
   
   Modifier la chaîne de connexion dans `schema_definition.py` (ligne 10) :
   ```python
   engine = create_engine("postgresql+psycopg2://USER:PASSWORD@localhost:5433/DATABASE_NAME")
   ```

4. **Lancer l'ingestion du datamart**
   ```bash
   uv run python ingestion_datamart.py
   ```

   Cela va :
   - Créer/réinitialiser les tables en PostgreSQL
   - Charger les données depuis `data/donnees_assainies.parquet`
   - Créer les dimensions et la table de faits

## 📁 Structure du Projet

```
module2-brief7/
├── README.md                           # Ce fichier
├── DATASHEET_TEMPLATE.md              # Documentation du dataset (conformité RGPD/AI Act)
├── data/
│   └── donnees_assainies.parquet      # Données source nettoyées
├── ingestion_datamart.py              # Script d'ingestion et transformation
├── schema_definition.py               # Définition des tables et modèle ORM
├── requetes.sql                       # Requêtes SQL analytiques utiles
├── data_pipeline.ipynb                # Notebook d'exploration (optionnel)
├── pyproject.toml                     # Dépendances du projet
└── uv.lock                            # Lock file des dépendances
```

## 🔄 Pipeline de Données

```
donnees_assainies.parquet
        ↓
[ingestion_datamart.py]
        ↓
    Création des dimensions
    (déduplication, ID auto-incrémentés)
        ↓
    Merge avec la table principale
    (jointure many-to-one)
        ↓
PostgreSQL
├── dim_equipement
├── dim_chef_foyer
├── dim_logement
├── dim_composition
├── dim_localisation
└── fact_niveau_pauvrete
```
