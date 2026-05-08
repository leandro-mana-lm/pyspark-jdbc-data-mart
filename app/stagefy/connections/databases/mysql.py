from ...interfaces import IDatabaseOptions
from .structure import CONNECTION, JDBC

MYSQL: IDatabaseOptions = {
    **CONNECTION,
    'format': 'jdbc',
    'driver': CONNECTION.get('driver', 'com.mysql.cj.jdbc.Driver'),
    'url': 'jdbc:mysql://{host}:{port}/{database}'.format(**JDBC),
}
