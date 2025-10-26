from db.conn import conectar_banco
import hashlib
from datetime import date


def verifica_usuario(usuario, senha) -> bool:
    # conexão com o banco
    connection = conectar_banco()
    cursor = connection.cursor()

    sql = """
        select cdsenhaoperweb 
        from operador
        where dsemailoper = :dsemailoper
    """
    params = {
        "dsemailoper": usuario,
    }
    try:
        cursor.execute(sql, params)

        # Retorno da consulta será sempre um único (unique constraint cdsenhaoperweb)
        resultado = cursor.fetchone()  # Essa é a melhor forma de fazer?
        if not resultado:
            return False
        senhaweb = resultado[0]
        # gera hashlib da senha informada
        hash_senha = hashlib.md5(senha.encode("utf-8")).hexdigest().lower()

        return senhaweb == hash_senha
    except:
        return False
    finally:
        cursor.close()
        connection.close()


def buscar_filiais():
    """Busca filiais do banco e retorna lista de dicionários"""
    try:
        connection = conectar_banco()
        cursor = connection.cursor()

        sql = """
            SELECT cdfilial, nmfilial
            FROM filial
            ORDER BY cdfilial
        """

        cursor.execute(sql)
        resultados = cursor.fetchall()

        # ✅ CONVERTE PARA LISTA DE DICIONÁRIOS
        filiais = []
        for cdfilial, nmfilial in resultados:
            filiais.append(
                {
                    "codigo": str(cdfilial),  # Converte para string se necessário
                    "nome": nmfilial,
                }
            )
        return filiais
    except Exception as e:
        print(f"Erro ao buscar filiais: {e}")
        return []  # Retorna lista vazia em caso de erro
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def buscar_grupfili():
    """Busca filiais do banco e retorna lista de dicionários"""
    try:
        connection = conectar_banco()
        cursor = connection.cursor()

        sql = """
            SELECT cdgrupfili, cdgrupfili||' - '||nmgrupfili nmgrupfili
            FROM ATU_DRO_GSINAIBI
            ORDER BY cdgrupfili
        """

        cursor.execute(sql)
        resultados = cursor.fetchall()

        # ✅ CONVERTE PARA LISTA DE DICIONÁRIOS
        grupfili = []
        for cdgrupfili, nmgrupfili in resultados:
            grupfili.append(
                {
                    "codigo": str(cdgrupfili),  # Converte para string se necessário
                    "nmgrupfili": nmgrupfili,
                }
            )
        return grupfili
    except Exception as e:
        print(f"Erro ao buscar grupo de filiais: {e}")
        return []  # Retorna lista vazia em caso de erro
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def insere_primeira_data(data_ini_atu, usuario):
    try:
        connection = conectar_banco()
        cursor = connection.cursor()

        sql = """
            INSERT INTO ATU_DRO_GSINAIBI(DTINICIALATUDIARIA)
            VALUES (:DTINICIALATUDIARIA)
        """

        params = {
            "DTINICIALATUDIARIA": data_ini_atu,
        }

        cursor.execute(sql, params)
        connection.commit()
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def busca_data_inicial_atu() -> date:
    try:
        connection = conectar_banco()
        cursor = connection.cursor()
        sql = """
            SELECT max(DTINICIALATUDIARIA) as dtinicialatudiaria, max(dtinicialatumanual) as dtinicialatumanual, max(dtfinalatumanual) as dtfinalatumanual
            FROM atu_dro_gsinaibi
        """
        cursor.execute(sql)
        data_inicial = cursor.fetchone()
        if data_inicial and data_inicial[0] is not None:
            return (
                data_inicial[0],
                data_inicial[1],
                data_inicial[2],
            )  # Retorna a data do banco
        else:
            return None, None, None
        # Indica que não tem data
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def retorna_nome_usuario(usuario):
    connection = conectar_banco()
    cursor = connection.cursor()

    sql = """
        select cdoperador, nmoperador 
        from operador
        where dsemailoper = :dsemailoper
    """
    params = {
        "dsemailoper": usuario,
    }
    try:
        cursor.execute(sql, params)

        resultado = cursor.fetchone()
    finally:
        return resultado[0], resultado[1]
