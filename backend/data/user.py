from data.data import pgpool

async def create(name, updated_at_client, updated_at_server, state, user_type, email, password_hash, lang, time_zone):
    async with pgpool.connection() as conn:
        await conn.execute("INSERT INTO users" + 
                    "(name, updated_at_client, updated_at_server, state, type, email, password_hash, lang, time_zone)" +
                    "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)", 
                    (name, updated_at_client, updated_at_server, state, user_type, email, password_hash, lang, time_zone))

async def check_exist():
    async with pgpool.connection() as conn:
        cur = await conn.execute("SELECT EXISTS (SELECT 1 FROM users);")
        res = await cur.fetchone()
        return res["exists"]

async def get_all():
    async with pgpool.connection() as conn:
        cur = await conn.execute("SELECT * FROM users")
        return await cur.fetchall()

async def get_by_id(id):
    async with pgpool.connection() as conn:
        cur = await conn.execute("SELECT * FROM users WHERE id = %s", (id,))
        return await cur.fetchone()

async def get_by_email(email):
    async with pgpool.connection() as conn:
        cur = await conn.execute("SELECT * FROM users WHERE email = %s", (email,))
        return await cur.fetchone()
