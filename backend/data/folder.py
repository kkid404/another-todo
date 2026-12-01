from data.data import pgpool

async def create(name, updated_at_client, updated_at_server, archived_at, color, owner_id):
    async with pgpool.connection() as conn:
        await conn.execute("INSERT INTO folders " +
                    "(name, updated_at_client, updated_at_server, " +
                    "archived_at, color, owner_id)" + 
                    "VALUES (%s, %s, %s, %s, %s, %s)",
                    (name, updated_at_client, updated_at_server, archived_at, color, owner_id))

async def get_all():
    async with pgpool.connection() as conn:
        cur = await conn.execute("SELECT * FROM folders")
        return await cur.fetchall()

async def get_by_id(id):
    async with pgpool.connection() as conn:
        cur = await conn.execute("SELECT * FROM folders WHERE id = %s", (id,))
        return await cur.fetchall()
