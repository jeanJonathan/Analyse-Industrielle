import pandas as pd

def load_dataset(path: str) -> pd.DataFrame:
    """
    Charge le dataset CSV et retourne un DataFrame pandas.

    Args:
        path (str): chemin du fichier CSV

    Returns:
        pd.DataFrame: données chargées
    """
    try:
        df = pd.read_csv(path)
        print(f"Dataset chargé avec succès : {df.shape[0]} lignes, {df.shape[1]} colonnes.")
        return df
    except Exception as e:
        print(f"Erreur lors du chargement du fichier : {e}")
        return None


def get_failure_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extrait uniquement les colonnes liées aux types de défaillances.

    Args:
        df (pd.DataFrame): dataset complet

    Returns:
        pd.DataFrame: sous-ensemble avec colonnes de défaillance
    """
    failure_cols = ["TWF", "HDF", "PWF", "OSF", "RNF"]
    return df[failure_cols]


if __name__ == "__main__":
    # Test 
    dataset_path = "ai4i2020_predictive_maintenance.csv"
    df = load_dataset(dataset_path)

    if df is not None:
        print("\nAperçu des 5 premières lignes :")
        print(df.head())

        print("\nSous-ensemble des colonnes de défaillance :")
        print(get_failure_columns(df).head())
