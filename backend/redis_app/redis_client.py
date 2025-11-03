import redis

# Docker: host is 'redis' because Django runs inside container
r = redis.Redis(host="redis", port=6379, db=0)

def create_or_update_user(user_id, name):
    key = f"user:{user_id}"
    r.set(key, name, ex=60)

def get_user(user_id):
    key = f"user:{user_id}"
    val = r.get(key)
    return val.decode() if val else None

def delete_user(user_id):
    key = f"user:{user_id}"
    r.delete(key)

def list_users():
    keys = r.keys("user:*")
    users = {k.decode().split(":")[1]: r.get(k).decode() for k in keys}
    return users
