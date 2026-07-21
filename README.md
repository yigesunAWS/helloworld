# helloworld — echo server

A tiny HTTP echo server in a Docker container. Send it a message, it sends the same message back.

## Build

```bash
docker build -t helloworld-echo .
```

## Run

```bash
docker run --rm -p 8080:8080 helloworld-echo
```

## Use

Echo a message via POST body:

```bash
curl -X POST http://localhost:8080 -d "hello there"
# -> hello there
```

Echo via GET query parameter:

```bash
curl "http://localhost:8080/?msg=hello%20there"
# -> hello there
```

## Configuration

| Env var | Default   | Description              |
|---------|-----------|--------------------------|
| `HOST`  | `0.0.0.0` | Bind address             |
| `PORT`  | `8080`    | Listen port              |

## Security note

This server has **no authentication** and echoes back whatever it receives.
It's intended for local development and testing. Do not expose it directly
to the public internet.
