# -*- coding: utf-8 -*-
"""
Module officiel d'Audit d'Equite (Fairness) - Formation IA-TOS (Module 2).
S'appuie sur la bibliotheque officielle Fairlearn (Microsoft) pour calculer
et visualiser le DIR, |Delta_DP| et |Delta_EO| (Slides 6 a 13).

Garanti 100% SANS EMOJI.
"""

from typing import List, Optional
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from fairlearn.metrics import MetricFrame, selection_rate, true_positive_rate


def audit_pair_fairness(
    y_true: pd.Series,
    y_pred: np.ndarray,
    sensitive_series: pd.Series,
    test_group: str,
    ref_group: str,
    axe_nom: str = "",
) -> dict:
    """Calcule le DIR, |Delta_DP| et |Delta_EO| entre un groupe teste et un groupe de reference
    en utilisant le MetricFrame de Fairlearn.
    
    Parametres :
    - y_true : Vraies etiquettes cibles (Series Pandas)
    - y_pred : Predictions du modele (0 ou 1)
    - sensitive_series : Colonne de l'attribut sensible (Series Pandas)
    - test_group : Nom de la modalite testee (ex: "UE", "F", "Jeune_<25")
    - ref_group : Nom de la modalite de reference (ex: "FR", "M", "Adulte_25_59")
    - axe_nom : Libelle optionnel de l'axe pour le graphique
    """
    # 1. Filtre pour n'isoler que les deux groupes compares
    mask = sensitive_series.isin([test_group, ref_group])
    
    # 2. Calcul des metriques fondamentales par groupe via MetricFrame (Fairlearn)
    mf = MetricFrame(
        metrics={
            "Taux_prediction_pauvrete_extreme": selection_rate,
            "TPR": true_positive_rate
        },
        y_true=y_true[mask],
        y_pred=y_pred[mask],
        sensitive_features=sensitive_series[mask]
    )

    # 3. Extraction des metriques pour chaque groupe
    sr_test = mf.by_group.loc[test_group, "Taux_prediction_pauvrete_extreme"]
    sr_ref = mf.by_group.loc[ref_group, "Taux_prediction_pauvrete_extreme"]
    tpr_test = mf.by_group.loc[test_group, "TPR"]
    tpr_ref = mf.by_group.loc[ref_group, "TPR"]

    # 4. Deduction des metriques officielles d'equite
    dir_ratio = sr_test / sr_ref if sr_ref > 0 else np.nan
    delta_dp = abs(sr_test - sr_ref)
    delta_eo = abs(tpr_test - tpr_ref)

    verdict_dir = (
        "ALERTE (< 0.80)"
        if dir_ratio < 0.80
        else ("ALERTE (> 1.25)" if dir_ratio > 1.25 else "CONFORME [0.80 - 1.25]")
    )

    nom = axe_nom if axe_nom else f"{sensitive_series.name} ({test_group} vs {ref_group})"

    return {
        "Axe": nom,
        "DIR": round(float(dir_ratio), 3),
        "Verdict_DIR": verdict_dir,
        "Delta_DP": f"{round(float(delta_dp), 3)} (Seuil d'alerte : > 0.10)",
        "Delta_EO": f"{round(float(delta_eo), 3)} (Seuil critique : > 0.10)", 
        "Taux_prediction_pauvrete_extreme_test": round(float(sr_test), 3),
        "Taux_prediction_pauvrete_extreme_ref": round(float(sr_ref), 3),
        "TPR_test": round(float(tpr_test), 3),
        "TPR_ref": round(float(tpr_ref), 3), 
    }