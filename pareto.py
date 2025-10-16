import pandas as pd
from analysis import count_failures
from data_loader import load_dataset

def prepare_pareto(df: pd.DataFrame) -> pd.DataFrame:
    """
    Prépare les données de Pareto à partir du dataset complet.

    Args:
        df (pd.DataFrame): dataset complet
    
    Returns:
        pd.DataFrame: tableau des pannes avec tri décroissant, %, % cumulé
    """
    # On réutilise la fonction de analysis.py
    pareto_df = count_failures(df)
    
    # Vérification simple
    if pareto_df.empty:
        print("Aucune donnée de panne détectée.")
    else:
        print("Données de Pareto préparées avec succès.")
    
    return pareto_df


if __name__ == "__main__":
    # Test 
    dataset_path = "ai4i2020_predictive_maintenance.csv"
    df = load_dataset(dataset_path)

    if df is not None:
        pareto_data = prepare_pareto(df)
        print("\nDonnées préparées pour le diagramme de Pareto :")
        print(pareto_data)
