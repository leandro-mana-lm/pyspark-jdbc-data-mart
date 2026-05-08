import os

from ...interfaces import IJDBC, IDatabaseAccess

CONNECTION: IDatabaseAccess = {
    'user': os.getenv('DB_USER', ''),
    'password': os.getenv('DB_PASSWORD', ''),
    'driver': os.getenv('JDBC_DRIVER_CLASS', ''),
}

JDBC: IJDBC = {
    'database': os.getenv('DB_NAME', ''),
    'host': os.getenv('DB_HOST', ''),
    'port': os.getenv('DB_PORT', ''),
}

INVALID_CONNECTION_VARIABLES = any([
    variable == '' or variable is None
    for variables in (CONNECTION, JDBC)
    for variable in variables.values()
])
