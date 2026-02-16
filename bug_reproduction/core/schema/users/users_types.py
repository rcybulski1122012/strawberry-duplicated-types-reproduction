from typing import TYPE_CHECKING, Annotated

import strawberry
import strawberry_django
from strawberry import auto
from strawberry.relay import Node
from strawberry_django.relay import DjangoCursorConnection

from bug_reproduction.core.models import User


if TYPE_CHECKING:
    from bug_reproduction.core.schema.a.a_types import (
        ModelAFilter,
        ModelAType,
    )
    from bug_reproduction.core.schema.c.c_types import (
        ModelCFilter,
        ModelCType,
    )


ModelATypeLazy = Annotated[
    "ModelAType", strawberry.lazy("bug_reproduction.core.schema.a.a_types")
]
ModelAFilterLazy = Annotated[
    "ModelAFilter", strawberry.lazy("bug_reproduction.core.schema.a.a_types")
]

ModelCTypeLazy = Annotated[
    "ModelCType",
    strawberry.lazy("bug_reproduction.core.schema.c.c_types"),
]
ModelCFilterLazy = Annotated[
    "ModelCFilter",
    strawberry.lazy("bug_reproduction.core.schema.c.c_types"),
]


@strawberry_django.filter_type(User, lookups=True)
class UserFilter:
    email: auto


@strawberry_django.type(
    User,
    name="User",
)
class UserType(Node):
    email: auto
    model_cs = strawberry_django.connection(
        graphql_type=DjangoCursorConnection[ModelCTypeLazy],
        filters=ModelCFilterLazy,
    )
    model_as = strawberry_django.connection(
        graphql_type=DjangoCursorConnection[ModelATypeLazy],
        filters=ModelAFilterLazy,
    )
