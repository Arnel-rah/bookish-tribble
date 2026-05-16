
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path

np.random.seed(42)

print("=" * 60)
print(" GÉNÉRATION DES DONNÉES DE VENTES E-COMMERCE")
print("=" * 60)

print("\n Génération des dates...")
start_date = datetime(2023, 1, 1)
dates = [start_date + timedelta(days=x) for x in range(365)]
print(f"✓ {len(dates)} jours disponibles")

print("\n Définition des produits...")
produits = ['Laptop', 'Smartphone', 'Tablette', 'Casque', 'Clavier',
            'Souris', 'Écran', 'Caméra', 'Imprimante', 'Routeur']
print(f"✓ {len(produits)} produits disponibles")

print("\n Création des données...")
data = {
    'id_commande': range(1001, 1501),
    'date': np.random.choice(np.array(dates, dtype='datetime64[D]'), 500),
    'id_client': np.random.randint(101, 201, 500),
    'produit': np.random.choice(produits, 500),
    'quantite': np.random.choice([1, 2, 3, 4, 5], 500, p=[0.6, 0.2, 0.1, 0.05, 0.05]),
    'region': np.random.choice(['Nord', 'Sud', 'Est', 'Ouest'], 500),
}

df = pd.DataFrame(data)

print("Ajout des colonnes calculées...")

categories = {
    'Laptop': 'Informatique',
    'Smartphone': 'Mobile',
    'Tablette': 'Mobile',
    'Casque': 'Audio',
    'Clavier': 'Informatique',
    'Souris': 'Informatique',
    'Écran': 'Informatique',
    'Caméra': 'Photo',
    'Imprimante': 'Informatique',
    'Routeur': 'Réseau'
}
df['categorie'] = df['produit'].map(categories)

prix_unitaires = {
    'Laptop': 899,
    'Smartphone': 499,
    'Tablette': 299,
    'Casque': 79,
    'Clavier': 49,
    'Souris': 29,
    'Écran': 199,
    'Caméra': 399,
    'Imprimante': 149,
    'Routeur': 89
}
df['prix_unitaire'] = df['produit'].map(prix_unitaires)

df['montant_total'] = df['quantite'] * df['prix_unitaire']

print("Tri des données par date...")
df = df.sort_values('date').reset_index(drop=True)

print("Création du répertoire...")
raw_dir = Path('data/raw')
raw_dir.mkdir(parents=True, exist_ok=True)
print(f"✓ Répertoire créé : {raw_dir.absolute()}")

print("Sauvegarde du CSV...")
csv_path = raw_dir / 'ventes_ecommerce.csv'
df.to_csv(csv_path, index=False)
print(f"✓ Fichier sauvegardé : {csv_path.absolute()}")
print(f"✓ Nombre de lignes dans le CSV : {len(df)}")

