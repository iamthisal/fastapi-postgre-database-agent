from psycopg_pool import ConnectionPool

DB_CONN_URL = "postgresql://postgres:1234@localhost:5432/keells"



#why we use a connection pool here
#it said to be instead of creating   separate connections we keep a pre created connection pool
#unlike http connections postgre connections stay a long time


pool = ConnectionPool(conninfo=DB_CONN_URL, max_size=10)


def get_db_conn():
    return pool.connection()




