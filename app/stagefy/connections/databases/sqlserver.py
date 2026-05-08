from ...interfaces import IDatabaseOptions
from .structure import CONNECTION, JDBC

SQLSERVER: IDatabaseOptions = {
    **CONNECTION,
    'format': 'jdbc',
    'driver': CONNECTION.get(
        'driver',
        'com.microsoft.sqlserver.jdbc.SQLServerDriver'
    ),
    'url': 'jdbc:sqlserver://{host}:{port};databaseName={database}'.format(
        **JDBC
    ),
}
