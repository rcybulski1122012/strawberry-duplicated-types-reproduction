from typing import TYPE_CHECKING, Annotated

import strawberry
import strawberry_django
from strawberry.relay import Node

from bug_reproduction.core.models import ModelC

if TYPE_CHECKING:
    from bug_reproduction.core.schema.b.b_types import (
        ModelBFilter,
        ModelBType,
    )
    from bug_reproduction.core.schema.users.users_types import UserFilter, UserType


UserTypeLazy = Annotated[
    "UserType", strawberry.lazy("bug_reproduction.core.schema.users.users_types")
]
UserFilterLazy = Annotated[
    "UserFilter", strawberry.lazy("bug_reproduction.core.schema.users.users_types")
]
ModelBTypeLazy = Annotated[
    "ModelBType",
    strawberry.lazy("bug_reproduction.core.schema.b.b_types"),
]
ModelBFilterLazy = Annotated[
    "ModelBFilter",
    strawberry.lazy("bug_reproduction.core.schema.b.b_types"),
]


@strawberry_django.filter_type(ModelC, lookups=True)
class ModelCFilter:
    model_b: ModelBFilterLazy | None


@strawberry_django.type(ModelC, name="ModelC")
class ModelCType(Node):
    user: UserTypeLazy
    model_b: ModelBTypeLazy | None
