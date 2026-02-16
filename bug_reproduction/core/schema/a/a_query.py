import strawberry
import strawberry_django


from .a_types import ModelAType


@strawberry.type
class ModelAQuery:
    model_a: ModelAType | None = strawberry_django.node()
