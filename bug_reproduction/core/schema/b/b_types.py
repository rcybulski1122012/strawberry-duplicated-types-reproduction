from typing import TYPE_CHECKING, Annotated

import strawberry
import strawberry_django
from strawberry import auto
from strawberry.relay import Node

from bug_reproduction.core.models import ModelB

if TYPE_CHECKING:
    from bug_reproduction.core.schema.c.c_types import ModelCType
    from bug_reproduction.core.schema.users.users_types import UserFilter, UserType


UserTypeLazy = Annotated[
    "UserType", strawberry.lazy("bug_reproduction.core.schema.users.users_types")
]
UserFilterLazy = Annotated[
    "UserFilter", strawberry.lazy("bug_reproduction.core.schema.users.users_types")
]

ModelCTypeLazy = Annotated[
    "ModelCType",
    strawberry.lazy("bug_reproduction.core.schema.c.c_types"),
]


@strawberry_django.order_type(ModelB)
class ModelBOrder:
    name: auto


@strawberry_django.filter_type(ModelB, lookups=True)
class ModelBFilter:
    name: auto


@strawberry_django.type(ModelB, name="ModelB")
class ModelBType(Node):
    name: auto
    user_bookings: list[ModelCTypeLazy]
    coordinators: list[UserTypeLazy] = strawberry_django.field(filters=UserFilterLazy)
