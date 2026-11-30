from data.data import conn

def create(name, updated_at_client, updated_at_server, archived_at, color, owner_id):
    conn.execute("INSERT INTO folders " +
                 "(name, updated_at_client, updated_at_server, " +
                 "archived_at, color, owner_id)" + 
                 "VALUES (%s, %s, %s, %s, %s, %s)",
                 (name, updated_at_client, updated_at_server, archived_at, color, owner_id))
    conn.commit()

def get_all():
   return conn.execute("SELECT * FROM folders").fetchall()

def get_by_id(id):
    return conn.execute("SELECT * FROM folders WHERE id = %s", (id,)).fetchall()
