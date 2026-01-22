from environs import Env

env = Env()
env.read_env()

DB_SERVER = env.str("DB_SERVER")
DB_DATABASE = env.str("DB_DATABASE")
DB_USER = env.str("DB_USER")
DB_PASSWORD = env.str("DB_PASSWORD")

BASE_URL = env.str("BASE_URL", default="http://localhost:8000")

API_USERNAME = env.str("API_USERNAME")
API_PASSWORD = env.str("API_PASSWORD")
