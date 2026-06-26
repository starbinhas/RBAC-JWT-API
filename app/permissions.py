from enum import Enum

from app.schemas import Role


class Permission(str, Enum):
    task_read = "task:read"
    task_create = "task:create"
    task_update = "task:update"
    task_delete = "task:delete"


ROLE_PERMISSIONS: dict[Role, set[Permission]] = {
    Role.viewer: {
        Permission.task_read,
    },
    Role.editor: {
        Permission.task_read,
        Permission.task_create,
        Permission.task_update,
    },
    Role.admin: {
        Permission.task_read,
        Permission.task_create,
        Permission.task_update,
        Permission.task_delete,
    },
}


def role_has_permission(role: Role, permission: Permission) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, set())