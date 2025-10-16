import matplotlib.pyplot as plt
import pandas as pd

def plot_pareto(pareto_df: pd.DataFrame, save_path: str = None) -> None:
    """
    Trace un diagramme de Pareto (histogramme + courbe cumulative).

    Args:
        pareto_df (pd.DataFrame): DataFrame contenant
            - Type de panne
            - Nombre de pannes
            - %
            - % cumulé
        save_path (str, optionnel): chemin pour sauvegarder l'image
    """
    
    # Vérification du contenu
    required_cols = ["Type de panne", "Nombre de pannes", "% cumulé"]
    if not all(col in pareto_df.columns for col in required_cols):
        raise ValueError(f"Le DataFrame doit contenir les colonnes : {required_cols}")
    
    # Définir style propre
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax1 = plt.subplots(figsize=(10, 6))
    
    # --- Histogramme (barres) ---
    ax1.bar(
        pareto_df["Type de panne"],
        pareto_df["Nombre de pannes"],
        color="skyblue",
        alpha=0.8,
        label="Nombre de pannes"
    )
    ax1.set_xlabel("Types de pannes", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Nombre de pannes", fontsize=12, fontweight="bold", color="steelblue")
    ax1.tick_params(axis="y", labelcolor="steelblue")
    
    # --- Courbe cumulative ---
    ax2 = ax1.twinx()
    ax2.plot(
        pareto_df["Type de panne"],
        pareto_df["% cumulé"],
        color="darkred",
        marker="o",
        linewidth=2,
        label="% cumulé"
    )
    ax2.set_ylabel("% cumulé", fontsize=12, fontweight="bold", color="darkred")
    ax2.tick_params(axis="y", labelcolor="darkred")
    ax2.set_ylim(0, 110)  # toujours de 0 à 100 %
    
    # --- Détails visuels ---
    for i, val in enumerate(pareto_df["% cumulé"]):
        ax2.text(i, val + 2, f"{val:.1f}%", ha="center", color="darkred", fontsize=9)
    
    for i, val in enumerate(pareto_df["Nombre de pannes"]):
        ax1.text(i, val + 1, f"{val}", ha="center", color="black", fontsize=9)
    
    # Titre
    plt.title("Diagramme de Pareto des pannes machines", fontsize=14, fontweight="bold")
    
    # Lignes de seuil (80 % → loi de Pareto)
    ax2.axhline(80, color="grey", linestyle="--", linewidth=1)
    ax2.text(len(pareto_df) - 1, 82, "Seuil 80%", color="grey")
    
    # Sauvegarde ou affichage
    if save_path:
        plt.savefig(save_path, bbox_inches="tight", dpi=300)
        print(f"Diagramme sauvegardé sous {save_path}")
    else:
        plt.show()


if __name__ == "__main__":
    # Test
    test_data = pd.DataFrame({
        "Type de panne": ["HDF", "OSF", "PWF", "TWF", "RNF"],
        "Nombre de pannes": [115, 98, 95, 46, 19],
        "%": [30.83, 26.27, 25.47, 12.33, 5.09],
        "% cumulé": [30.83, 57.10, 82.57, 94.90, 99.99]
    })
    
    plot_pareto(test_data)
