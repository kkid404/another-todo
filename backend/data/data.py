import os
from psycopg_pool import AsyncConnectionPool
from psycopg.rows import dict_row



pgpool = AsyncConnectionPool(
        conninfo=os.environ["DATABASE_URL"], 
        open=False,
        kwargs={"row_factory": dict_row}
)
