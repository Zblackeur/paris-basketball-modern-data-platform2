from ingestion.services.snowflake_connection import get_connection
import snowflake.connector

try:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            CURRENT_ACCOUNT(),
            CURRENT_REGION(),
            CURRENT_USER(),
            CURRENT_ROLE(),
            CURRENT_DATABASE(),
            CURRENT_SCHEMA(),
            CURRENT_WAREHOUSE();
    """)

    result = cursor.fetchone()

    print("\n===================================")
    print("Connexion Snowflake réussie !")
    print("===================================")
    print(f"Compte     : {result[0]}")
    print(f"Région     : {result[1]}")
    print(f"Utilisateur: {result[2]}")
    print(f"Rôle       : {result[3]}")
    print(f"Base       : {result[4]}")
    print(f"Schéma     : {result[5]}")
    print(f"Warehouse  : {result[6]}")
    print("===================================\n")

except snowflake.connector.errors.Error as e:
    print("\nErreur Snowflake :")
    print(e)

finally:
    try:
        cursor.close()
        conn.close()
    except Exception:
        pass