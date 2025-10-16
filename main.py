import os
from data_loader import load_dataset
from pareto import prepare_pareto
from visualization import plot_pareto

def main():
    """
    Pipeline complet :
    1. Charger le dataset
    2. Préparer les données Pareto
    3. Visualiser et sauvegarder le graphique
    """
    
    # --- 1. Charger les données ---
    dataset_path = "ai4i2020_predictive_maintenance.csv"
    df = load_dataset(dataset_path)

    if df is None:
        print("Impossible de charger les données. Arrêt du programme.")
        return

    # --- 2. Préparer les données Pareto ---
    pareto_data = prepare_pareto(df)

    # --- 3. Visualiser et sauvegarder ---
    output_dir = "reports"
    os.makedirs(output_dir, exist_ok=True)  # créer le dossier s'il n'existe pas
    save_path = os.path.join(output_dir, "pareto_pannes.png")

    plot_pareto(pareto_data, save_path=save_path)
    print("Analyse Pareto terminée avec succès.")


if __name__ == "__main__":
    main()
