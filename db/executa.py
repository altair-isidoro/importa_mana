from db.conn import conectar_banco
from datetime import datetime
import streamlit as st


def executar_importacao(
    dtinicialatumanual,
    dtfinalatumanual,
    cdfilialatumanual,
    cdgrupoatumanual,
    cod_usuario,
    nome_usuario,
    manual,
):
    try:
        # 1. Fazer consultas no Oracle
        connection = conectar_banco()
        cursor = connection.cursor()

        sql = """
            update ATU_DRO_GSINAIBI
            set DTINICIALATUMANUAL = :DTINICIALATUMANUAL, 
            DTFINALATUMANUAL = :DTFINALATUMANUAL, 
            CDFILIALATUMANUAL = :CDFILIALATUMANUAL,
            CDGRUPOATUMANUAL = :CDGRUPOATUMANUAL,
            CDOPERAROODR = SUBSTR(:CDOPERAROODR, -4),
            NMOPERADOR = :NMOPERADOR,
            DTLOGALTERACAO = SYSDATE
        """

        params = {
            "DTINICIALATUMANUAL": dtinicialatumanual,
            "DTFINALATUMANUAL": dtfinalatumanual,
            "CDFILIALATUMANUAL": cdfilialatumanual,
            "CDGRUPOATUMANUAL": cdgrupoatumanual,
            "CDOPERAROODR": cod_usuario,
            "NMOPERADOR": nome_usuario,
        }

        cursor.execute(sql, params)
        connection.commit()

        cursor.callproc("ATU_DRO_GSINAIBI_DASHBOARD", [manual])
        connection.commit()
    except Exception as e:
        st.error(f"❌ Erro na importação: {str(e)}")
    finally:
        cursor.close()
        connection.close()
