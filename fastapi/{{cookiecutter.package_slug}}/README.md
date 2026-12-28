# {{cookiecutter.package_name}}

{{cookiecutter.description}}

This is a multi-tenant [FastAPI](https://fastapi.tiangolo.com/) service backed by
Postgres, with sign-in handled by [Clerk](https://clerk.com/). Users, roles, and
tenants are stored in the `platform` schema, and each tenant's data is stored in a
schema of its own.

## Development

This package uses the following tooling:

- [Alembic](https://alembic.sqlalchemy.org/) - database migrations
- [Docker](https://docs.docker.com/) - local database and deployment image
- [MyPy](https://www.mypy-lang.org/) - static type checking
- [PyTest](https://docs.pytest.org/en/stable/) - testing framework
- [pytest-cov](https://pytest-cov.readthedocs.io/) - coverage reporting
- [Ruff](https://docs.astral.sh/ruff/) - linting and formatting
- [Semantic Versioning](https://semver.org/) - `Major.Minor.Patch`
- [UV](https://docs.astral.sh/uv/) - environment management

### Setting up a development environment

1. Clone this repo and `cd` into it.
2. Create the virtual environment, and install the package with its development
   dependencies.
   ```shell
   uv sync --extra dev
   ```
   This also creates `uv.lock` if it doesn't exist yet. Commit it, since the Docker
   build needs it.
3. Install [pre-commit](https://pre-commit.com/) hooks.
   ```shell
   uv run pre-commit install
   ```
4. Copy `.env.example` to `.env`, and set `CLERK_SECRET_KEY` to the secret key of your
   Clerk application.

### Running the service

Start the database, bring its schemas up to date, then start the service:

```shell
docker compose up -d --wait postgres
uv run --env-file .env {{cookiecutter.package_slug}}-database-migrate
uv run --env-file .env uvicorn {{cookiecutter.package_slug}}:app --reload
```

Or run all of it in Docker:

```shell
docker compose build
docker compose run --rm {{cookiecutter.package_slug}} {{cookiecutter.package_slug}}-database-migrate
docker compose up -d
```

The API is then available at <http://localhost:8000>, with interactive docs at `/docs`.

Requests must come from a registered user, so add the first one directly to the
database, using their user ID from the Clerk dashboard:

```shell
docker compose exec postgres psql -U app -c "INSERT INTO platform.users
  (id, name, email, clerk_id)
  VALUES (gen_random_uuid(), 'Your Name', 'you@example.com', 'user_...')"
```

### Database migrations

The `platform` schema and the tenant schemas have separate migration histories, in
`src/{{cookiecutter.package_slug}}/database/migrations`. New tenants are created at the latest revision,
but the service **doesn't** upgrade existing schemas when it starts. Run this as part of
every deployment, before starting the new version:

```shell
{{cookiecutter.package_slug}}-database-migrate
```

Each schema is upgraded in its own transaction. If a tenant fails, the others are still
upgraded, and the command lists the failures and exits with a non-zero status. It's safe
to run again. If the old version was still serving requests during the deployment, run it
once more after the old version stops, to catch any tenants created in the meantime.

After changing a model, generate the revisions, review them, and then apply them with the
command above:

```shell
uv run --env-file .env {{cookiecutter.package_slug}}-generate-revision -m "describe the change"
```

To run Alembic directly, choose a history with `-n`:

```shell
uv run --env-file .env alembic -n platform history
uv run --env-file .env alembic -n tenant -x schema=tenant_<uuid hex> upgrade head
```

### Testing

```shell
docker compose up -d --wait postgres
uv run pytest -q
```

The tests in `tests/integration` run the service against a temporary database, using the
YAML scenarios in `tests/integration/manifests`. They're skipped if Postgres isn't
running; set `TEST_DATABASE_ADMIN_URL` to use a different server. They bypass sign-in, so
they don't need Clerk credentials. `tests/test_auth.py` checks that sign-in is required.

### Other useful commands

```shell
uv run ruff check --fix
uv run ruff format
uv run mypy src
```
