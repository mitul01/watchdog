# Watchdog

Track expenses through messaging apps. Watchdog is a Telegram bot backed by a GraphQL API and PostgreSQL, packaged with [Carvel](https://carvel.dev) for Kubernetes.

## Layout

| Folder | What it holds | Stack |
|---|---|---|
| [`bots/`](bots/) | Messaging bots (Telegram) | Python 3.10 |
| [`graphql/`](graphql/) | Backend API | Java 17, Spring Boot 3.2, PostgreSQL |
| [`reactor/`](reactor/) | Published Carvel packages and repository releases | Carvel |

## Run locally

### 1. Backend

Needs Java 17, Maven and PostgreSQL.

```bash
createdb watchdog
cd graphql
mvn spring-boot:run \
  -DPOSTGRES_HOST=localhost -DPOSTGRES_DB=watchdog \
  -DPOSTGRES_USER=<user> -DPOSTGRES_PASSWORD=<password>
```

GraphiQL is at <http://localhost:8080/graphiql?path=/graphql>.

To load test data, after the service has started:

```bash
psql -h localhost -U <user> -d watchdog -f src/main/resources/sql/data.sql
```

### 2. Telegram bot

Create a bot with [@BotFather](https://t.me/BotFather), then:

```bash
cd bots
pip install -r requirements-telegram.txt
export BOT_TOKEN=<token>
export WATCHDOG_GRAPHQL_URL=http://localhost:8080/graphql
make telegram-bot
```

Never commit the token.

## Release flow

1. **Release:** a push to `main` that changes `bots/` or `graphql/` runs semantic-release. For a releasable commit, it builds the image and Carvel package, pushes them to `ghcr.io` and adds the package to `reactor/packages/`.
2. **Promote:** a change in `reactor/packages/` bundles the latest version of each package into a package repository and records it in `reactor/releases/<version>/`.

Deployment to a cluster is not automated in this repo.

| Workflow | Runs on |
|---|---|
| `bots-lint` | Pull requests changing `bots/` |
| `graphql-test` | Pull requests changing `graphql/` |
| `bots-release` | Pushes to `main` changing `bots/`, or manually |
| `graphql-release` | Pushes to `main` changing `graphql/`, or manually |
| `promote` | Pushes to `main` changing `reactor/packages/`, or manually |

The release and promote workflows need a `PAT` repository secret with the `repo` and `write:packages` scopes.

## Versioning

Commits follow [Conventional Commits](https://www.conventionalcommits.org):

| Commit | Release |
|---|---|
| `fix(bots): ...` | Patch |
| `feat(graphql): ...` | Minor |
| `feat!: ...` or a `BREAKING CHANGE:` footer | Major |

Each component has its own tags (`bots-vX.Y.Z`, `graphql-vX.Y.Z`). The scope does not limit which component is released: keep `fix` and `feat` commits to one folder, and expect that they can also bump the other component at its next release.

## Contributing

1. Open an issue and label it `bots` or `graphql`.
2. Create a branch from `main`.
3. Open a pull request and wait for the checks to pass.
4. Get a review, then merge.
