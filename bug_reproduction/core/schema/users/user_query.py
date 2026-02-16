import strawberry
import strawberry_django

from bug_reproduction.core.schema.users.users_types import UserType


@strawberry.type
class UsersQueries:
    user: UserType | None = strawberry_django.node()
