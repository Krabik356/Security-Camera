import os
from dotenv import load_dotenv

env_names = ["TG_TOKEN", "DB_NAME", "DB_USER", "DB_PASSWORD", "OPENROUTER_TOKEN", "JOKE_MODEL"]

def get_envs():
    load_dotenv()
    envs = {}
    for name in env_names:
        envs[name] = os.getenv(name)

    return envs