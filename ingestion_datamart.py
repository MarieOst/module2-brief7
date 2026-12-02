
import pandas as pd
from schema_definition import engine


df = pd.read_parquet("data/donnees_assainies.parquet")

df["id_menage"] = range(1, len(df) + 1)

# Dimensions

cols_eqpt = [
    "nombre_tablettes",
    "nombre_telephones",
    "computer",
    "television",
    "refrig"
]

df_eqpt = (df[cols_eqpt].drop_duplicates().reset_index(drop=True))

# 1. Dédupliquer les combinaisons uniques de la dimension équipement
df_eqpt["id_equipement"] = range(1, len(df_eqpt) + 1)

# 2. Rajouter la clé technique à la table de faits via une jointure many-to-one
df = df.merge(df_eqpt, on=cols_eqpt, how="left", validate="many_to_one")

cols_chef = ["age_chef_menage",
             "sexe_chef_menage",
             "etat_civil_chef_menage",
             "handicap_chef_menage",
             "niveau_education_chef_menage"]

df_chef = df[cols_chef].drop_duplicates().reset_index(drop=True)
df_chef["id_chef_menage"] = range(1, len(df_chef) + 1)
df = df.merge(df_chef, on=cols_chef, how="left", validate="many_to_one")

cols_loc = ["zone",
            "region"]
df_loc = df[cols_loc].drop_duplicates().reset_index(drop=True)
df_loc["id_localisation"] = range(1, len(df_loc) + 1)
df = df.merge(df_loc, on=cols_loc, how="left", validate="many_to_one")

cols_log = [
    "nombre_chambres",
    "nombre_pieces",
    "nombre_personnes_par_chambre",
    "statut_occupation",
    "type_toilettes",
    "energie_cuisine",
    "materiau_sol",
    "materiau_murs",
    "materiau_toit",
    "source_electricite",
    "approvisionnement_eau",
    "elimination_dechets",
    "ind_surpopulation_chambre",
    "ind_surpopulation_menage"
]

df_log = df[cols_log].drop_duplicates().reset_index(drop=True)
df_log["id_logement"] = range(1, len(df_log) + 1)
df = df.merge(df_log, on=cols_log, how="left", validate="many_to_one")

cols_compo = [
    "taille_menage",
    "nombre_personnes_vivant_menage",
    "nombre_personnes_menage",
    "nombre_enfants",
    "nombre_adultes",
    "nombre_personnes_65_plus",
    "nombre_hommes_menage",
    "nombre_femmes_menage",
    "taux_dependance",
    "niveau_education_homme_principal",
    "niveau_education_femme_principale"
]
df_compo = df[cols_compo].drop_duplicates().reset_index(drop=True)
df_compo["id_composition"] = range(1, len(df_compo) + 1)
df = df.merge(df_compo, on=cols_compo, how="left", validate="many_to_one")


# Table de faits : mesures + clés étrangères
mesures = [
    "niveau_pauvrete",
    "loyer_mensuel",
    "loyer_manquant",
    "niveau_education_moyen"
]

df_niv = df[
    ["id_equipement", "id_chef_menage", "id_localisation", "id_logement", "id_composition", 
     *mesures]
].copy()



print(f"Dataframes prêts à être chargés !")

df_eqpt.to_sql("dim_equipement", engine, if_exists="append", index=False)
df_chef.to_sql("dim_chef_menage", engine, if_exists="append", index=False)
df_loc.to_sql("dim_localisation", engine, if_exists="append", index=False)
df_log.to_sql("dim_logement", engine, if_exists="append", index=False)
df_compo.to_sql("dim_composition", engine, if_exists="append", index=False)
df_niv.to_sql("fact_niveau_pauvrete", engine, if_exists="append", index=False)

print(f"[OK] Ingestion terminée : {len(df_eqpt)} équipements, {len(df_chef)} chefs de ménage, {len(df_loc)} localisations, {len(df_log)} logements, {len(df_compo)} compositions, {len(df_niv)} ménages !")