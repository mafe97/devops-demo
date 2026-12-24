# devops-demo

Small Flask API packaged as a container, with a CI/CD pipeline on GitHub Actions.
It is a compact example of the workflow: **test → build → scan → publish → deploy**.

![CI](../../actions/workflows/ci.yml/badge.svg)

## What it shows

| Area | What is in this repo |
| --- | --- |
| Containers | Multi-stage `Dockerfile`, non-root user, `HEALTHCHECK`, `docker-compose.yml` |
| CI | Lint (`ruff`) and unit tests (`pytest`) on every pull request |
| Security | Image vulnerability scan with Trivy; the build fails on fixable HIGH/CRITICAL findings |
| Delivery | Image published to GitHub Container Registry on pushes to `main` |
| Deploy | Manual workflow that pulls the image on a VPS over SSH and checks `/health` |

## Endpoints

- `GET /` returns the service name and version.
- `GET /health` returns `status` and uptime. It is used by the container health check and the deploy step.

## Run locally

```bash
# Without Docker
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
python -m app.main            # http://localhost:8000

# With Docker
docker compose up --build
curl http://localhost:8000/health
```

## Pipeline

```
pull request ──► lint + tests
push to main ──► lint + tests ──► build image ──► Trivy scan ──► smoke test ──► push to GHCR
manual       ──► deploy.yml  ──► SSH to VPS ──► docker pull/run ──► /health check
```

Image tags: the commit SHA (immutable) and `latest`.

## Deploy setup

The manual deploy workflow needs an environment named `production` and these secrets:
`VPS_HOST`, `VPS_USER`, `VPS_SSH_KEY`. The VPS needs Docker installed and the
package visibility set so it can pull `ghcr.io/<owner>/<repo>`.

## Possible next steps

- Put the container behind a reverse proxy (Caddy or Nginx) with TLS.
- Describe the VPS with Terraform and configure it with Ansible.
- Add metrics and alerts (Prometheus and Grafana).
