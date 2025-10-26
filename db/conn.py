import oracledb

def conectar_banco():
    return oracledb.connect(user="base_local", password="Hepburn85", host="localhost", port=1521, service_name ="XEPDB1")
