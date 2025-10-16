import pandas as pd
from data_loader import load_dataset, get_failure_columns

def count_failures(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compte le nombre de pannes par type et calcule leur pourcentage.

    Args:
        df (pd.DataFrame): dataset complet avec colonnes de défaillance

    Returns:
        pd.DataFrame: tableau avec nb de pannes, % et % cumulés
    """
    # Extraire uniquement les colonnes de défaillance
    failure_df = get_failure_columns(df)

    # Somme par colonne (chaque colonne est un type de panne)
    failures_count = failure_df.sum()

    # Créer un DataFrame avec résultats
    result = pd.DataFrame({
        "Type de panne": failures_count.index,
        "Nombre de pannes": failures_count.values
    })

    # Trier par nombre décroissant
    result = result.sort_values(by="Nombre de pannes", ascending=False).reset_index(drop=True)

    # Ajouter pourcentage
    total_failures = result["Nombre de pannes"].sum()
    result["%"] = (result["Nombre de pannes"] / total_failures * 100).round(2)

    # Ajouter % cumulés
    result["% cumulé"] = result["%"].cumsum().round(2)

    return result


if __name__ == "__main__":
    # Test
    dataset_path = "ai4i2020_predictive_maintenance.csv"
    df = load_dataset(dataset_path)

    if df is not None:
        stats = count_failures(df)
        print("\n Statistiques des pannes :")
        print(stats)
