-- 1. COMPOSITION : Niveau de pauvreté moyen par taille de ménage
SELECT 
    c.taille_menage,
    COUNT(f.id_menage) as nb_menages,
    ROUND(AVG(f.niveau_pauvrete), 2) as classe_pauvrete_moyenne,
    ROUND(AVG(CASE WHEN f.loyer_manquant = 0 THEN f.loyer_mensuel END), 2) as loyer_moyen,
    MIN(f.niveau_pauvrete) as pauvrete_min,
    MAX(f.niveau_pauvrete) as pauvrete_max
FROM fact_niveau_pauvrete f
JOIN dim_composition c ON f.id_composition = c.id_composition
GROUP BY c.taille_menage
ORDER BY c.taille_menage;


-- 2. LOCALISATION : Disparités régionales de pauvreté
SELECT 
    l.region,
    l.zone,
    COUNT(f.id_menage) as nb_menages,
    ROUND(AVG(f.niveau_pauvrete), 2) as pauvrete_moyenne
FROM fact_niveau_pauvrete f
JOIN dim_localisation l ON f.id_localisation = l.id_localisation
GROUP BY l.region, l.zone
ORDER BY pauvrete_moyenne DESC;

-- 3. LOGEMENT : Impact du statut d'occupation sur la pauvreté
SELECT 
    lg.statut_occupation,
    lg.type_toilettes,
    COUNT(f.id_menage) as nb_menages,
    ROUND(AVG(f.niveau_pauvrete), 2) as pauvrete_moyenne,
    ROUND(AVG(CASE WHEN f.loyer_manquant = 0 THEN f.loyer_mensuel END), 2) as loyer_moyen,
    ROUND(AVG(lg.ind_surpopulation_chambre), 2) as ind_surpopulation_moyen
FROM fact_niveau_pauvrete f
JOIN dim_logement lg ON f.id_logement = lg.id_logement
GROUP BY lg.statut_occupation, lg.type_toilettes
ORDER BY pauvrete_moyenne DESC;

-- 4. ÉQUIPEMENT : Corrélation équipements-pauvreté
SELECT 
    f.niveau_pauvrete,
    COUNT(f.id_menage) as nb_menages,
    ROUND(AVG(e.nombre_tablettes)::numeric, 2) as tablettes_moyennes,
	ROUND(AVG(e.nombre_telephones)::numeric, 2) as telephones_moyens,
	ROUND(AVG(e.computer)::numeric, 2) as ordi_moyens,
    ROUND(AVG(e.television)::numeric, 2) as tv_moyennes,
	ROUND(AVG(e.refrig)::numeric, 2) as frigo_moyens
FROM fact_niveau_pauvrete f
JOIN dim_equipement e ON f.id_equipement = e.id_equipement
GROUP BY f.niveau_pauvrete
ORDER BY f.niveau_pauvrete;

-- 5. CHEF DE MENAGE : Impact de l'éducation 
SELECT 
    cf.niveau_education_chef_menage,
    COUNT(f.id_menage) as nb_menages,
    ROUND(AVG(f.niveau_pauvrete), 2) as pauvrete_moyenne
FROM fact_niveau_pauvrete f
JOIN dim_chef_menage cf ON f.id_chef_menage = cf.id_chef_menage
GROUP BY cf.niveau_education_chef_menage
ORDER BY pauvrete_moyenne DESC;