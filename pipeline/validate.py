import duckdb

db_path = "ventes.duckdb"
# Liste des colonnes que l'on doit obligatoirement avoir
required_columns = {"date", "produit", "categorie", "quantite", "prix_unitaire", "ville"}

con = duckdb.connect(db_path)

# 1. Vérification des colonnes
columns = con.execute("DESCRIBE ventes_raw").fetchall()
existing_columns = {col[0] for col in columns}
missing = required_columns - existing_columns

if missing:
    con.close()
    raise ValueError(f"Colonnes manquantes : {missing}")

# 2. Vérification des valeurs nulles (vides) sur les colonnes critiques
null_count = con.execute("""
    SELECT COUNT(*) FROM ventes_raw
    WHERE produit IS NULL OR quantite IS NULL OR prix_unitaire IS NULL
""").fetchone()[0]

con.close()

if null_count > 0:
    raise ValueError(f"Données invalides : {null_count} lignes incomplètes")
else:
    print("Validation réussie : schéma et qualité minimale OK")