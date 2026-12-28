import psycopg
from psycopg_pool import AsyncConnectionPool
from psycopg.rows import dict_row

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
        await cur.execute("SELECT state FROM users WHERE id=%s", (user_id,))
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

async def find_free_camera(conn, camera_id):
    async with conn.cursor() as cur:
        await cur.execute("SELECT EXISTS (SELECT TRUE FROM cameras WHERE id=%s)", (camera_id,))
        if not (await cur.fetchone())[0]:
            return False

        await cur.execute("SELECT owner FROM cameras WHERE id=%s", (camera_id,))
        if (await cur.fetchone())[0]:
            return False

        return True

async def register_camera(conn, camera_id, owner_id, password):
    async with conn.cursor() as cur:
        await cur.execute("UPDATE cameras SET owner=%s, password=%s WHERE id=%s", (owner_id, password, camera_id))
        await cur.execute("INSERT INTO relationships(user_id, camera_id) VALUES(%s, %s)", (owner_id, camera_id))

async def find_camera(conn, camera_id):
    async with conn.cursor() as cur:
        await cur.execute("SELECT EXISTS(SELECT TRUE FROM cameras WHERE id=%s)", (camera_id,))
        return (await cur.fetchone())[0]

async def join_camera(conn, camera_id, password, user_id):
    async with conn.cursor() as cur:
        await cur.execute("SELECT EXISTS(SELECT TRUE FROM cameras WHERE id=%s AND password=%s)", (camera_id, password))
        if not (await cur.fetchone())[0]:
            return False

        await cur.execute("INSERT INTO relationships(camera_id, user_id) VALUES(%s, %s)", (camera_id, user_id))
        return True

async def get_cameras_data(conn, camera_id):
    async with conn.cursor(row_factory=dict_row) as cur:
        await cur.execute("SELECT * FROM cameras WHERE id=%s", (camera_id,))
        return (await cur.fetchone())

async def set_cameras_working_state(conn, camera_id, is_working):
    async with conn.cursor() as cur:
        await cur.execute("UPDATE cameras SET is_working=%s WHERE id=%s", (is_working, camera_id))

async def change_cameras_name(conn, camera_id, name):
    async with conn.cursor() as cur:
        await cur.execute("UPDATE cameras SET name=%s WHERE id=%s", (name, camera_id))

async def change_cameras_password(conn, camera_id, password):
    async with conn.cursor() as cur:
        await cur.execute("UPDATE cameras SET password=%s WHERE id=%s", (password, camera_id))

async def delete_camera(conn, camera_id):
    async with conn.cursor() as cur:
        await cur.execute("DELETE FROM cameras WHERE id=%s", (camera_id,))
        await cur.execute("INSERT INTO cameras(id, name, is_working) VALUES(%s, %s, %s)", (camera_id, "DefaultCamera", False))






