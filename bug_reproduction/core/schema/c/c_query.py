import strawberry
import strawberry_django

from .c_types import ModelCType


@strawberry.type
class ModelCQuery:
    model_c: ModelCType | None = strawberry_django.node()
