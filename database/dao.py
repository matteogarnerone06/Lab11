from database.DB_connect import DBConnect
from model.stazioni import Stazione
from model.tratta import Tratte


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    def _get_stazioni(self):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = '''SELECT * FROM stazione'''
        cursor.execute(query)
        result = []
        for row in cursor:
            stazione = Stazione(row["id"],row["nome"],row["localita"],row["altitudine"],row["binari"],row["attiva"])
            result.append(stazione)

        conn.close()
        return result

    def _get_tratte(self) -> dict:
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = '''SELECT * FROM tratta'''
        cursor.execute(query)
        result = {}
        for row in cursor:
            tratte = Tratte(row["id"],row["id_stazione1"],row["id_stazione2"],row["distanza"],row["tipo"],row["durata"],row["anno"])
            result[tratte.id] = tratte


        conn.close()
        return result

