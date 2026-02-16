from strawberry import Schema
from strawberry.tools import merge_types

from bug_reproduction.core.schema.a.a_query import ModelAQuery
from bug_reproduction.core.schema.b.b_query import ModelBQuery
from bug_reproduction.core.schema.c.c_query import ModelCQuery

Query = merge_types(
    "Query",
    (
        ModelAQuery,
        ModelBQuery,
        ModelCQuery
    )
)

schema = Schema(query=Query)
