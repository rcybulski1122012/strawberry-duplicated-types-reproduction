# Duplicated Types Bug Reproduction

## Project Setup

1. Run Postgres using `docker-compose.yml`:
    ```shell
    docker-compose up -d
    ```

2. Install dependencies:
    ```shell
    poetry install
    ```

3. Run the server:
   ```shell
   poetry run ./manage.py runserver
   ```

Running the server should result in the following error:

```
  error: Type `UserFilter` is defined multiple times in the schema

       @ bug_reproduction/core/schema/users/users_types.py:41

    40 | @strawberry_django.filter_type(User, lookups=True)
  ❱ 41 | class UserFilter:
               ^^^^^^^^^^ first class defined here
    42 |     email: auto

       @ bug_reproduction/core/schema/users/users_types.py:41

    40 | @strawberry_django.filter_type(User, lookups=True)
  ❱ 41 | class UserFilter:
               ^^^^^^^^^^ second class defined here
    42 |     email: auto


  To fix this error you should either rename the type or remove the duplicated definition.

  Read more about this error on https://errors.strawberry.rocks/duplicated-type-name
```
