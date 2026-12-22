import os

env_names = ["TG_TOKEN"]

def get_envs():
    envs = {}
    for name in env_names:
        envs[name] = os.getenv(name)

    return envs