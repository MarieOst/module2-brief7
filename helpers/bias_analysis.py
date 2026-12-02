import pandas as pd

df = pd.read_parquet('data/donnees_assainies.parquet')

print('=== DISTRIBUTION GEOGRAPHIQUE ===')
print('\nPar region:')
print(df['region'].value_counts())
print('\nPar zone:')
print(df['zone'].value_counts())

print('\n=== DISTRIBUTION PAR AGE ===')
print(df['age_chef_menage'].describe())

print('\n=== DISTRIBUTION PAR SEXE ===')
print(df['sexe_chef_menage'].value_counts())

print('\n=== DISTRIBUTION VARIABLE CIBLE ===')
print(df['niveau_pauvrete'].value_counts().sort_index())
print(f'\nProportions:')
print(df['niveau_pauvrete'].value_counts(normalize=True).sort_index())

print('\n=== HANDICAP ===')
print(df['handicap_chef_menage'].value_counts())

print('\n=== EDUCATION ===')
print(df['niveau_education_chef_menage'].value_counts().dropna())

print('\n=== TAILLE MENAGE ===')
print(df['taille_menage'].describe())

print('\n=== DOUBLONS POTENTIELS ===')
print(f'Total lignes: {len(df)}')
print(f'IDs uniques: {df["id_menage"].nunique()}')
print(f'Doublons potentiels: {len(df) - df["id_menage"].nunique()}')
