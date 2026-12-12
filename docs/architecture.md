# Architecture overview

MariaNetwork has two execution paths. The Flask website handles accounts and serves an opening explorer that runs in the browser. The Python chess engine runs independently and uses the chess core to search positions.

## Chess rules and search

[Chess core](../src/chess_core/) owns the board and its rules. A [Position](../src/chess_core/position.py) starts from a Forsyth–Edwards Notation (FEN) string. It builds the board and pieces, tracks the side to move, castling rights, en passant target, and move counters, and asks each active [Figure](../src/chess_core/figure.py) to generate moves. `make_move` updates the current position. `after_move` produces a child position so search can explore a move while preserving the parent.

[ChessEngine](../src/chess_engine/chess_engine.py) uses `Node` to hold a position. Its depth-limited search generates children with `after_move` and returns a boolean result. The [core tests](../tests/) cover positions, move generation, and special moves including castling and en passant.

## Website

The [Flask app factory](../src/myapp/presentation/flask_app/app.py) loads configuration, calls [bootstrap](../src/myapp/bootstrap/container.py) to construct the use cases, and registers the main and authentication blueprints. Views access those use cases through `app.extensions["use_cases"]`.

| Layer in `src/myapp/` | Responsibility |
| --- | --- |
| [Presentation](../src/myapp/presentation/flask_app/) | Flask routes handle requests, sessions, and redirects. Jinja templates render pages. CSS and JavaScript live in `static/`. |
| [Application](../src/myapp/application/) | Registration, login, and current-user lookup. The use cases depend on interfaces for the user repository, unit of work, and password hasher. |
| [Domain](../src/myapp/domain/) | User, game, and move entities, game enums, and application-specific errors. |
| [Infrastructure](../src/myapp/infrastructure/) | SQLAlchemy models, sessions, repositories, transaction handling, Werkzeug password hashing, and configuration. |
| [Bootstrap](../src/myapp/bootstrap/) | Connects application interfaces to concrete infrastructure implementations. |

### Login and dashboard

1. The browser submits the login form to `POST /auth/login`. The [auth view](../src/myapp/presentation/flask_app/blueprints/auth/views.py) passes the credentials to the login use case.
2. The use case looks up the user through the repository and verifies the password hash. On success, the view stores the user ID in the Flask session and redirects to `/`.
3. The [main view](../src/myapp/presentation/flask_app/blueprints/main/views.py) uses the session ID to load the user and renders the dashboard. A signed-out visitor is redirected to login.

After the page loads, the [opening explorer](../src/myapp/presentation/flask_app/static/opening-study.js) replays curated move sequences locally. Selecting a move updates the browser board. Board color and coordinate preferences use browser local storage. This workflow is independent of the Python search engine and the database.

## Database and deployment

The [Alembic migrations](../migrations/versions/) define the PostgreSQL schema for users, games, and moves. The web application currently wires up user persistence for account operations.

[Docker Compose](../docker-compose.yml) defines three services. `marianet-postgres` stores database files in the `psql_data` volume. The one-shot `migrations` service applies the schema, and `app` serves Flask. Both depend on the PostgreSQL health check and can start independently once it passes. See the [command guide](commands.md) for operational commands.

## Possible future deployment

The website could later use separate engine instances, a database replica, and a cache.
