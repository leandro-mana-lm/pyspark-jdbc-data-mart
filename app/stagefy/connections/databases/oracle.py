from ...interfaces import IDatabaseOptions
from .structure import CONNECTION, JDBC

ORACLE: IDatabaseOptions = {
    **CONNECTION,
    'format': 'jdbc',
    'driver': CONNECTION.get('driver', 'oracle.jdbc.OracleDriver'),
    'url': 'jdbc:oracle:thin:@//{host}:{port}:{database}'.format(**JDBC),
}
