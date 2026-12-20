# Docker and CI/CD Setup

This guide adds containerization and independent GitHub Actions pipelines to the existing Product and Order FastAPI services.

## Added files

```text
product-service/
  Dockerfile
  .dockerignore

order-service/
  Dockerfile
  .dockerignore

.github/workflows/
  product-service-ci-cd.yml
  order-service-ci-cd.yml

docker-compose.yml
DOCKER_CICD_SETUP.md
```

## Important repository-specific settings

- Product API listens on port `8001`.
- Order API listens on port `8002`.
- MongoDB is shared as one container but the applications use separate databases: `product_db` and `order_db`.
- In Compose, MongoDB is reached using `mongodb:27017`.
- In Compose, Order Service reaches Product Service using `http://product-service:8001`.
- Do not copy `.env` files into Docker images. Compose injects the required runtime environment variables.

## 1. Build and run both services

Run these commands from the repository root:

```powershell
docker compose config
docker compose build
docker compose up -d
docker compose ps
```

View logs:

```powershell
docker compose logs -f product-service
docker compose logs -f order-service
```

Swagger:

- Product: http://localhost:8001/docs
- Order: http://localhost:8002/docs

Stop containers:

```powershell
docker compose down
```

Stop containers and delete the MongoDB volume (this permanently deletes local container database data):

```powershell
docker compose down -v
```

Do not use `-v` if you want to retain database records.

## 2. Test the service-to-service flow

1. Open Product Swagger at `http://localhost:8001/docs`.
2. Create a product using `POST /products/`.
3. Copy the returned product `id`.
4. Open Order Swagger at `http://localhost:8002/docs`.
5. Place an order using `POST /orders/` and the copied product ID.
6. Verify that Product Service stock decreases.
7. Cancel the order and verify that stock is restored.

## 3. Build images independently

Product image:

```powershell
docker build -t ecommerce-product-service:local ./product-service
```

Order image:

```powershell
docker build -t ecommerce-order-service:local ./order-service
```

The Compose file builds these same services and supplies the correct Docker network configuration.

## 4. GitHub Actions behavior

There are two separate workflows:

- `product-service-ci-cd.yml` runs when files under `product-service/**` change.
- `order-service-ci-cd.yml` runs when files under `order-service/**` change.

Each workflow:
1. Installs the service dependencies plus Ruff and Bandit.
2. Runs Ruff.
3. Runs Bandit.
4. Runs Pytest if that service has test files.
5. Checks Python syntax.
6. Builds its Docker image.
7. Scans the image with Trivy for CRITICAL vulnerabilities.
8. On a push to `main`, publishes the image to GHCR.

The current repository did not contain service test directories when this setup was prepared. The workflows therefore emit a warning and continue when tests are absent. Add actual tests under `product-service/tests/` and `order-service/tests/` to activate the Pytest steps.

## 5. GitHub Container Registry

The workflows use the automatically provided `GITHUB_TOKEN`; no personal access token is required for this workflow.

The expected image names are:

- `ghcr.io/gowthami-lp/ecommerce-product-service`
- `ghcr.io/gowthami-lp/ecommerce-order-service`

Images are tagged with the commit SHA and `latest`. The package visibility may initially be private. Adjust it in the package settings if you want public pulls.

If publishing fails with a package permission error, check the repository's Actions settings and ensure the workflow is allowed to read and write packages.

## 6. CI versus CD

These workflows implement continuous integration, Docker image building, vulnerability scanning, and continuous delivery to GHCR.

They do not deploy to a running production server. Actual continuous deployment requires a deployment target (for example, a Linux VM, Azure Container Apps, AWS ECS, or Kubernetes) and deployment credentials/secrets. Those details are intentionally not invented in this package.

## 7. Safety notes

- Never commit `.env` files, passwords, or database credentials.
- The Dockerfiles copy only `requirements.txt` and `app/`, not local virtual environments.
- The MongoDB volume persists data across ordinary container restarts.
- A Trivy CRITICAL finding fails the image job. Review the finding and update the affected base image or dependency rather than blindly suppressing it.
