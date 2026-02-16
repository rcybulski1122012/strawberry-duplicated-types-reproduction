import strawberry
import strawberry_django

from .b_types import ModelBType


@strawberry.type
class ModelBQuery:
    model_b: ModelBType | None = strawberry_django.node()
