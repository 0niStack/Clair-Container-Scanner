# Clair scanner lab

Clair 4.9.0 (combo mode) + PostgreSQL 16, scanned with `clairctl`.

## Requirements
Docker with Compose (or `podman compose`), make, curl, python3, internet access.

## Run
```bash
make install     # download clairctl into ./bin
make up          # start PostgreSQL and Clair
make logs        # wait until the updates finish (Ctrl+C to leave)
make scan        # scans ubuntu:20.04
make scan IMAGE=docker.io/library/nginx:1.20
```
Podman: `make up COMPOSE="podman compose"`

## Results
- `results/<image>.json`: raw Clair report
- `results/<image>.md`: severity counts and a table of CVEs

## Troubleshooting
| Problem | Cause / fix |
|---|---|
| 0 findings on the first scan | The database is still downloading. Wait, then scan again. |
| 0 findings on RHEL-based images | Add `rhel` to `updaters.sets`, then `make down up`. |
| Local image not found | The image must be in a registry that Clair can reach. Push it first. |
| Connection refused | `make logs` and `curl -i localhost:8089/healthz` |

Clair checks OS packages and some language packages. It does not check npm packages or secrets.

## Stop
`make down` keeps the database. `make clean` deletes it.
