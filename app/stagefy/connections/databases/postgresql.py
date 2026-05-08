from ...interfaces import IDatabaseOptions
from .structure import CONNECTION, JDBC

POSTGRESQL: IDatabaseOptions = {
    **CONNECTION,
    'format': 'jdbc',
    'driver': CONNECTION.get('driver', 'org.postgresql.Driver'),
    'url': 'jdbc:postgresql://{host}:{port}/{database}'.format(**JDBC),
}
