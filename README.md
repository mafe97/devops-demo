# devops-demo

API pequeña en Flask, empaquetada en un contenedor y con un pipeline de CI/CD en GitHub Actions.
Es un ejemplo compacto del flujo **probar → construir → escanear → publicar → desplegar**.

[![CI](https://github.com/mafe97/devops-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/mafe97/devops-demo/actions/workflows/ci.yml)

## Qué incluye

| Área | En este repositorio |
| --- | --- |
| Contenedores | `Dockerfile` multi-stage, usuario sin privilegios, `HEALTHCHECK` y `docker-compose.yml` |
| Integración continua | Lint (`ruff`) y pruebas unitarias (`pytest`) en cada pull request y push a `main` |
| Seguridad | Escaneo de la imagen con Trivy; el pipeline falla ante hallazgos HIGH o CRITICAL que tengan corrección |
| Entrega | Imagen publicada en GitHub Container Registry con cada push a `main` |
| Despliegue | Workflow manual que descarga la imagen en un VPS por SSH y verifica `/health` |

## Endpoints

- `GET /` devuelve el nombre del servicio y la versión.
- `GET /health` devuelve el estado y el tiempo activo. Lo usan el `HEALTHCHECK` y el despliegue.

## Ejecutar en local

```bash
# Sin Docker
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check . && pytest -q
python -m app.main            # http://localhost:8000

# Con Docker
docker compose up --build
curl http://localhost:8000/health
```

## Pipeline

```
pull request ──► lint + pruebas
push a main  ──► lint + pruebas ──► construir ──► escaneo Trivy ──► prueba de humo ──► publicar en GHCR
manual       ──► deploy.yml ──► SSH al VPS ──► docker pull/run ──► verificar /health
```

Etiquetas de la imagen: el SHA del commit (inmutable) y `latest`.

## Configurar el despliegue

El workflow manual necesita un entorno llamado `production` y los secretos `VPS_HOST`, `VPS_USER` y `VPS_SSH_KEY`. El VPS debe tener Docker instalado y permiso para descargar `ghcr.io/mafe97/devops-demo`.

El despliegue todavía no se ha probado contra un servidor real.

## Próximos pasos

- Proxy inverso (Caddy o Nginx) con TLS delante del contenedor.
- Describir el VPS con Terraform y configurarlo con Ansible.
- Métricas y alertas con Prometheus y Grafana.
