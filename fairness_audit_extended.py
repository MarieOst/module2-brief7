# =============================================================================
# BLOC D'AUDIT FAIRNESS COMPLÉMENTAIRE - À insérer dans data_pipeline.ipynb
# =============================================================================

"""
Audits manquants pour compléter les contrôles de fairness :
1. Audit par tranche d'âge (variable sensible souvent oubliée)
2. Audit par région/zone (géographique)
3. Vérification des variables proxies
4. Audit du déséquilibre de classe
5. Comparaison des métriques par classe avec/sans attributs sensibles
"""

from helpers.fairness import audit_pair_fairness
from sklearn.metrics import f1_score, recall_score, precision_score, confusion_matrix
import pandas as pd
import numpy as np

# Recréer les tranches d'âge pour l'audit
X_test['tranche_age'] = pd.cut(
    X_test['age_chef_menage'] if 'age_chef_menage' in X_test.columns else df.loc[X_test.index, 'age_chef_menage'],
    bins=[0, 25, 35, 45, 55, 65, 100],
    labels=['18-24', '25-34', '35-44', '45-54', '55-64', '65+']
)

# 1. AUDIT PAR TRANCHE D'ÂGE
print("\n" + "="*70)
print("1. AUDIT FAIRNESS PAR TRANCHE D'ÂGE (variable sensible)")
print("="*70)
audit_pair_fairness(
    y_test, y_pred, 
    sensitive_features=X_test['tranche_age'],
    metric_name='Tranche_Age',
    model_name='Modèle complet'
)

# 2. AUDIT PAR RÉGION
if 'region' in X_test.columns:
    print("\n" + "="*70)
    print("2. AUDIT FAIRNESS PAR RÉGION (variable géographique)")
    print("="*70)
    audit_pair_fairness(
        y_test, y_pred,
        sensitive_features=X_test['region'],
        metric_name='Region',
        model_name='Modèle complet'
    )

# 3. AUDIT PAR ZONE (urbain/rural)
if 'zone' in X_test.columns:
    print("\n" + "="*70)
    print("3. AUDIT FAIRNESS PAR ZONE (urbain vs rural)")
    print("="*70)
    audit_pair_fairness(
        y_test, y_pred,
        sensitive_features=X_test['zone'],
        metric_name='Zone',
        model_name='Modèle complet'
    )

# 4. VÉRIFICATION DES VARIABLES PROXIES
print("\n" + "="*70)
print("4. ANALYSE DES VARIABLES PROXIES")
print("="*70)
print("\nCorrélation entre variables sensibles et géographiques :")
proxy_check = df[['sexe_chef_menage', 'handicap_chef_menage', 'age_chef_menage', 
                   'region', 'zone']].corr(numeric_only=True)
print(proxy_check)
print("\n⚠️  Interprétation : Si corrélation > |0.1|, la variable est un proxy indirect")

# 5. DISTRIBUTION DE LA VARIABLE CIBLE
print("\n" + "="*70)
print("5. DÉSÉQUILIBRE DE CLASSE - ANALYSE DÉTAILLÉE")
print("="*70)
class_dist = pd.Series(y_test).value_counts(normalize=True).sort_index()
print("\nDistribution vraies valeurs (y_test) :")
for level, prop in class_dist.items():
    print(f"  Niveau {level}: {prop*100:.1f}%")

pred_dist = pd.Series(y_pred).value_counts(normalize=True).sort_index()
print("\nDistribution prédictions (y_pred) :")
for level, prop in pred_dist.items():
    print(f"  Niveau {level}: {prop*100:.1f}%")

# 6. MÉTRIQUES PAR CLASSE (macro vs weighted)
print("\n" + "="*70)
print("6. MÉTRIQUES DE PERFORMANCE PAR CLASSE")
print("="*70)
print(f"\nF1-score macro-averaged (équitable): {f1_score(y_test, y_pred, average='macro'):.3f}")
print(f"F1-score weighted (pénalise déséquilibre): {f1_score(y_test, y_pred, average='weighted'):.3f}")
print(f"Recall macro-averaged: {recall_score(y_test, y_pred, average='macro', zero_division=0):.3f}")
print(f"Precision macro-averaged: {precision_score(y_test, y_pred, average='macro', zero_division=0):.3f}")

print("\nMatrice de confusion (lignes=vraies, colonnes=prédites) :")
print(confusion_matrix(y_test, y_pred))

# 7. RECOMMANDATION D'ÉQUILIBRAGE
print("\n" + "="*70)
print("7. RECOMMANDATIONS D'ÉQUILIBRAGE")
print("="*70)
print("""
Pour améliorer la fairness sur classes minoritaires :

✅ OPTION 1 : SMOTE (Synthetic Minority Oversampling)
   from imblearn.over_sampling import SMOTE
   X_train_balanced, y_train_balanced = SMOTE(random_state=42).fit_resample(X_train, y_train)
   model.fit(X_train_balanced, y_train_balanced)

✅ OPTION 2 : Class Weight (pénaliser erreurs classe minoritaire)
   LogisticRegression(class_weight='balanced')
   RandomForestClassifier(class_weight='balanced_subsample')

✅ OPTION 3 : Stratification au split
   train_test_split(..., stratify=y, test_size=0.2, random_state=42)

✅ OPTION 4 : Métriques adaptées
   Privilégier F1-macro, recall-macro au lieu d'accuracy
   Évaluer séparément par classe
""")
