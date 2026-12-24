import psycopg
from psycopg_pool import AsyncConnectionPool

def get_pool(min_size, max_size, dbname, user, password):
    return AsyncConnectionPool(
        conninfo=f'dbname={dbname} user={user} password={password}',
        min_size=min_size,
        max_size=max_size,
        open=False,
        kwargs={"autocommit": True}
    )

async def find_user(conn, user_id):
    async with conn.cursor() as cur:
        await cur.execute("SELECT EXISTS (SELECT TRUE FROM users WHERE id=%s)", (user_id,))
        data = (await cur.fetchone())[0]

        if data:
            return True
        return False

async def get_users_state(conn, user_id):
    async with conn.cursor() as cur:
        await cur.execute("SELECT state FROM users WHERE id=%s", user_id)
        state = (await cur.fetchone())[0]
        return state

async def add_user(conn, user_id, name):
    async with conn.cursor() as cur:
        await cur.execute("INSERT INTO users(id, name, state) VALUES(%s, %s, 'language')", (user_id, name))

async def change_users_state(conn, user_id, state):
    async with conn.cursor() as cur:
        await cur.execute("UPDATE users SET state=%s WHERE id=%s", (state, user_id))

async def get_users_language(conn, user_id):
    async with conn.cursor() as cur:
        await cur.execute("SELECT language FROM users WHERE id=%s", (user_id,))
        language = (await cur.fetchone())[0]
        return language

async def change_users_language(conn, user_id, language):
    async with conn.cursor() as cur:
        await cur.execute("UPDATE users SET language=%s WHERE id=%s", (language, user_id))