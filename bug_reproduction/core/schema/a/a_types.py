from typing import TYPE_CHECKING, Annotated

import strawberry
import strawberry_django
from strawberry import auto
from strawberry.relay import Node

from bug_reproduction.core.models import ModelA

if TYPE_CHECKING:
    from bug_reproduction.core.schema.users.users_types import UserFilter, UserType

UserTypeLazy = Annotated[
    "UserType", strawberry.lazy("bug_reproduction.core.schema.users.users_types")
]
UserFilterLazy = Annotated[
    "UserFilter", strawberry.lazy("bug_reproduction.core.schema.users.users_types")
]


@strawberry_django.filter_type(ModelA, lookups=True)
class ModelAFilter:
    name: auto
    user: UserFilterLazy | None


@strawberry_django.type(ModelA, name="ModelA")
class ModelAType(Node):
    name: auto
    user: UserTypeLazy
