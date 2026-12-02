# Datasheet for Dataset — Modèle Standard (Gebru et al., 2021)

> **Référence** : Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., & Crawford, K. (2021). *Datasheets for Datasets*. Communications of the ACM, 64(12), 86-92.  
> **Objectif** : Documenter la traçabilité, la représentativité, les biais potentiels, les droits d'usage et la gouvernance d'un jeu de données destiné à l'IA/ML (conformité AI Act & RGPD).

---

## 1. Motivation (Motivation)

* **Pourquoi ce jeu de données a-t-il été créé ?**  
  Analyser et prédire les niveaux de pauvreté des ménages en fonction de leurs caractéristiques socio-démographiques, de logement et de composition.
* **Qui l'a créé ?**  
  Le jeu de données a été récupéré sur Kaggle, proposé dans le cadre d'un défi, et adapaté.
* **Qui a financé la création du jeu de données ?**  
  Interne formation.
* **Autres remarques sur la motivation :**  
NA

---

## 2. Composition (Composition)

* **Que représentent les instances du dataset ?**  
  Chaque ligne représente un ménage avec ses caractéristiques démographiques, son habitat, son équipement, et son niveau de pauvreté.
* **Combien d'instances contient le dataset ?**  
  2973 ménages (selon les données `donnees_assainies.parquet`).
* **Le dataset est-il un échantillon d'un ensemble plus large ?**  
  Il reprend les données du jeu de données d'origine de Kaggle avec améliorations.
* **Quelles sont les caractéristiques (features) de chaque instance ?**  
  
  | Colonne | Type | Description |
  |---------|------|-------------|
  | id_menage | String | Identifiant unique du ménage |
  | age_chef_menage | Float | Âge du chef de ménage |
  | sexe_chef_menage | String | Sexe du chef de ménage |
  | etat_civil_chef_menage | String | État civil du chef de ménage |
  | handicap_chef_menage | Float | Indicateur de handicap du chef |
  | niveau_education_chef_menage | Float | Niveau d'éducation du chef |
  | identifiant_chef_menage | String | Identifiant du chef de ménage |
  | nombre_tablettes | Float | Nombre de tablettes au foyer |
  | nombre_telephones | Float | Nombre de téléphones au foyer |
  | computer | Float | Indicateur de possession d'ordinateur |
  | television | Float | Indicateur de possession de TV |
  | refrig | Float | Indicateur de possession de réfrigérateur |
  | zone | String | Zone géographique |
  | region | String | Région géographique |
  | nombre_chambres | Int | Nombre de chambres |
  | nombre_pieces | Int | Nombre de pièces |
  | nombre_personnes_par_chambre | Float | Densité : personnes par chambre |
  | statut_occupation | String | Statut d'occupation du logement |
  | type_toilettes | String | Type de toilettes |
  | energie_cuisine | String | Source d'énergie pour la cuisine |
  | materiau_sol | String | Matériau du sol |
  | materiau_murs | String | Matériau des murs |
  | materiau_toit | String | Matériau du toit |
  | source_electricite | String | Source d'électricité |
  | approvisionnement_eau | String | Source d'approvisionnement en eau |
  | elimination_dechets | String | Mode d'élimination des déchets |
  | ind_surpopulation_chambre | Float | Indice de surpopulation par chambre |
  | ind_surpopulation_menage | Float | Indice de surpopulation du ménage |
  | taille_menage | Float | Taille du ménage (nombre total) |
  | nombre_personnes_vivant_menage | Int | Nombre de personnes vivant au foyer |
  | nombre_personnes_menage | Int | Nombre de personnes du ménage |
  | nombre_enfants | Int | Nombre d'enfants |
  | nombre_adultes | Int | Nombre d'adultes |
  | nombre_personnes_65_plus | Int | Nombre de personnes âgées de 65+ |
  | nombre_hommes_menage | Int | Nombre d'hommes |
  | nombre_femmes_menage | Int | Nombre de femmes |
  | taux_dependance | Float | Taux de dépendance du ménage |
  | niveau_education_homme_principal | Int | Niveau d'éducation homme principal |
  | niveau_education_femme_principale | Int | Niveau d'éducation femme principale |
  | **niveau_pauvrete** | Int | **Variable cible : niveau de pauvreté** |
  | loyer_mensuel | Float | Loyer mensuel (€) |
  | loyer_manquant | Float | Indicateur : loyer renseigné (0/1) |
  | niveau_education_moyen | Float | Niveau d'éducation moyen du ménage |
* **Y a-t-il des données manquantes ? Si oui, comment sont-elles représentées et réparties ?**  
  Pas de données manquantes.
* **Les relations entre les instances sont-elles explicitées ?**  
  Non, les instances sont indépendantes.
* **Y a-t-il des splits officiels (train / dev / test) ?**  
  Non
* **Y a-t-il des erreurs, du bruit ou des redondances connus ?**  
  Non
* **Le dataset est-il autosuffisant ou dépend-il de ressources externes ?**  
  Autosuffisant : toutes les données nécessaires sont présentes dans le fichier parquet.
* **Le dataset contient-il des données confidentielles, sensibles ou protégées (RGPD art. 9 & 10) ?**  
  Oui : sexe_chef_foyer, age_chef_foyer, situation maritale (etat_civil), handicap (protégé art. 9 RGPD), niveau d'éducation.
* **Le dataset contient-il des données identifiantes ou réidentifiables (PII) ?**  
  Non
---

## 3. Processus de Collecte (Collection Process)

* **Comment les données ont-elles été collectées ou générées ?**  
  Issues d'un jeu de données de Kaggle : https://www.kaggle.com/competitions/costa-rican-household-poverty-prediction/overview à partir de données de IADB.
* **Quels mécanismes ont été utilisés pour collecter les données ?**  
  Téléversement du fichier CSV train.csv
* **Qui a été impliqué dans la collecte et comment ont-ils été rémunérés/informés ?**  
  RAS
* **Sur quelle période temporelle les données ont-elles été collectées ?**  
  Pas de date renseignées.
* **Y a-t-il eu un échantillonnage ou un filtrage des données sources ?**  
  Non
* **Le consentement préalable des personnes a-t-il été recueilli ?**  
  Oui
* **Un mécanisme de notification ou d'information a-t-il été mis en place ?**  
  Non
* **Une analyse d'impact sur la protection des données (AIPD / DPIA) a-t-elle été menée ?**  
  Nons

---

## 4. Prétraitement, Nettoyage et Étiquetage (Preprocessing / Cleaning / Labeling)

* **Quels prétraitements ou transformations ont été appliqués ?**  
  
  **Nettoyage des données manquantes** :
  - Remplissage (fillna) : `source_electricite` → "INCONNU", `materiau_toit` → "INCONNU"
  - Remplissage à zéro : `nombre_tablettes` → 0, `loyer_mensuel` → 0
  - Niveau d'éducation moyen : KNN Imputer
  
  **Suppression de colonnes** :
  - Colonnes catégoriques one-hot encodées supprimées après transformation (cols_region, cols_zone, cols_sanitario, cols_cuisine, cols_murs, cols_sol, cols_toit, cols_eau, cols_electricite, cols_dechets)
  - Colonnes de sexe et état civil non encodées : `cols_sexe`, `cols_etat_civil`
  - Colonne identifiante : `chef_menage`
  - Colonnes dérivées : `nb_actifs`, `nb_pers_dependante`, `presence_tablette`
  
  **Encodage** :
  - Variables catégoriques encodées (OneHotEncoder)
  - Conversion en entier (`.astype(int)`) pour certaines colonnes
  
  **Mise à l'échelle (Scaling)** :
  - Normalisation des variables numériques via StandardScaler
  - Inverse transform appliquée après imputation
  
  **Imputation statistique** :
  - Imputation des valeurs manquantes sur variables numériques
  - `dropna=False` pour conserver les données manquantes dans les analyses

* **La "vérité terrain" (label `y`) est-elle brute ou dérivée ?**  
  Brute : `niveau_pauvrete` est utilisée directement comme variable cible (entier). Une version **binaire** est créée pour certains modèles : `y_binaire = (y == 1).astype(int)` pour classification binaire.

* **Qui a labellisé ou validé les étiquettes ?**  
  IDB

* **Quelle est la qualité / cohérence de la labellisation ?**  
  *(À compléter : validité de la variable cible, distribution, cohérence temporelle.)*

* **Les données sources brutes sont-elles conservées et accessibles ?**  
  Oui : `data/donnees_assainies.parquet` contient le jeu source complet avant transformation. Code de transformation et imputation stocké dans Git.

* **Le code de prétraitement est-il versionné et reproductible ?**  
  Oui : 
  - Pipeline complet documenté dans `data_pipeline.ipynb` (notebook Jupyter)
  - Transformations reproductibles via scikit-learn Pipeline
  - Dépendances versionnées : `pyproject.toml` + `uv.lock`

---

## 5. Utilisations Prévues et Usages Non Recommandés (Uses)

* **Quels sont les cas d'usage prévus et validés pour ce dataset ?**  
  Entraînement de modèles de classification/régression pour prédire le niveau de pauvreté en fonction des caractéristiques socio-démographiques et habitationnelles.
* **Le dataset a-t-il déjà été utilisé dans des travaux ou produits antérieurs ?**  
  Oui
* **Quels sont les usages explicitement NON recommandés ou dangereux (Out-of-scope) ?**  
  - Prise de décision automatique sans recours humain pour l'octroi de prestations sociales
  - Ciblage discriminatoire basé sur les variables sensibles (sexe, handicap, situation maritale)
  - Généralisation à d'autres contextes géographiques ou temporels que ceux couverts
* **Quelles sont les limites de représentativité et les biais connus ?**  
  
  **Biais géographique - Sur-représentation urbaine** :
  - Zone urbaine : 2 128 ménages (71.6%) vs Zone rurale : 845 ménages (28.4%)
  - Région Central : 1 757 ménages (59.1%) vs autres régions : 16.9% (Huetar Atlántica), 9.1% (Chorotega), 8.3% (Brunca), 7.7% (Huetar Norte), 6.6% (Pacífico Central)
  - **Impact** : Modèle moins représentatif pour populations rurales et régions périphériques
  
  **Biais démographique - Sur-représentation masculine et d'âge moyen** :
  - Chefs de foyer hommes : 1 810 (60.9%) vs femmes : 1 163 (39.1%)
  - Âge moyen : 50.8 ans (écart-type : 15.8) ; médiane : 50 ans
  - Sous-représentation des jeunes (< 25 ans) et sur-représentation des 35-65 ans
  - **Impact** : Biais de genre et de structure d'âge ; peu de données sur ménages dirigés par des jeunes
  
  **Biais sur la variable cible - Déséquilibre classe 4 (non-pauvres)** :
  - Niveau 1 (pauvres extrêmes) : 222 (7.5%)
  - Niveau 2 : 442 (14.9%)
  - Niveau 3 : 355 (11.9%)
  - Niveau 4 (non-pauvres) : **1 954 (65.7%)** ← classe largement majoritaire
  - **Impact** : Risque de biais de prédiction favorisant la classe 4 ; performances faibles sur classes minoritaires
  
  **Biais sur le handicap - Forte sous-représentation** :
  - Chefs sans handicap : 2 732 (91.9%) vs avec handicap : 241 (8.1%)
  - **Impact** : Peu de données pour étudier l'impact du handicap sur la pauvreté
  
  
  **Pas de biais temporel détecté** :
  - Données statiques (pas de dimension temporelle)
  - Snapshots à une seule date
  
  **Pas de doublons** :
  - Chaque ménage apparaît une seule fois

---

## 6. Distribution et Accès (Distribution)

* **Le dataset est-il public, restreint ou confidentiel ?**  
  Public
* **Comment et par qui le dataset peut-il être obtenu ?**  
  Demande Github
* **Sous quelle licence ou quelles conditions d'utilisation est-il distribué ?**  
  Propriétaire - Usage interne uniquement
* **Y a-t-il des restrictions d'exportation ou de localisation des données ?**  
  Non
* **Date de première mise à disposition et version actuelle :**  
  v1.0.0 (données nettoyées et prêtes pour l'ingestion en datamart)

---

## 7. Maintenance et Gouvernance (Maintenance)

* **Qui est responsable de la maintenance du dataset ?**  
  MarieOst sur GitHub
* **Le dataset sera-t-il mis à jour ? Si oui, à quelle fréquence et comment ?**  
  Non
* **Comment les utilisateurs peuvent-ils signaler des erreurs ou des biais constatés ?**  
  GitHub issues
* **Quelle est la politique en cas de demande d'effacement ou de rectification (droit à l'oubli RGPD) ?**  
  NA
* **Politique d'obsolescence (Sunset / Deprecation policy) :**  
  NA

---

## 8. Synthèse des Contrôles d'Équité & Conformité (Fairness & Compliance Checklist)

| Contrôle | Statut (Oui / Non / Partiel) | Détails / Mesures d'atténuation |
| :--- | :---: | :--- |
| **Variables sensibles identifiées** | Oui | `sexe_chef_menage`, `age_chef_menage`, `etat_civil_chef_menage`, `handicap_chef_menage`, `niveau_education_chef_menage`, `region`, `zone` |
| **Corrélations avec variables autorises** | Oui | Audit Spearman : corrélations détectées entre sensibles et features autorisées ; variables proxies identifiées |
| **Audit des disparités de sous-groupes (DIR)** | Partiel | ✅ Handicap et sexe auditées via `audit_pair_fairness()` ; ❌ Âge et région/zone à auditer |
| **Représentativité par classe cible** | Partiel | Données : 2 973 ménages ; **déséquilibre majeur** : niveau 4 (65.7%) vs niveau 1 (7.5%) |
| **Mitigation du déséquilibre de classe** | Partiel | Stratification train/test en place ; ❌ SMOTE ou class_weight non appliqués |
| **Comparaison avec/sans attributs sensibles** | Oui | Modèles entraînés avec et sans colonnes sensibles ; écarts de fairness mesurés (DIR) |
| **Conformité RGPD (Art. 9-10)** | Partiel | Variables sensibles détectées et documentées ; ❌ AIPD/DPIA à formaliser ; ❌ Politique d'effacement non définie |
| **Conformité AI Act (Système à haut risque)** | Partiel | ✅ Transparence des données et métriques de fairness ; ❌ Registre de traitements à compléter ; ❌ Plan d'audit continu non défini |

### Recommandations prioritaires :

1. **Équilibrer les classes** : Implémenter SMOTE ou `class_weight='balanced'` pour éviter biais vers niveau 4
2. **Auditer variables manquantes** : Ajouter audits pour âge (par tranche) et région
3. **Formaliser AIPD/DPIA** : Documentation juridique requise pour RGPD/AI Act
4. **Établir métriques macros** : Passer de accuracy à F1-macro et rappel-macro pour classes minoritaires
5. **Plan de gouvernance** : Responsable, fréquence de ré-audit, escalade en cas de dérive fairness
