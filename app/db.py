users: dict[str, dict] = {}


def get_user(username: str) -> dict | None:
    return users.get(username)


def create_user(username: str, hashed_password: str, role: str) -> dict:
    user = {
        "username": username,
        "hashed_password": hashed_password,
        "role": role
    }
    users[username] = user
    return user