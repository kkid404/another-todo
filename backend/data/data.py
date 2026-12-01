import os
from psycopg_pool import AsyncConnectionPool

pgpool = AsyncConnectionPool(
        conninfo=os.environ["DATABASE_URL"], open=False
)
