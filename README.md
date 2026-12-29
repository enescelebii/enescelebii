<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/header.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/light/header.svg" />
  <img src="assets/dark/header.svg" alt="Enes Çelebi — Backend & DevOps Engineer" width="100%" />
</picture>

<br />

I design, ship, and operate distributed backend systems, AI infrastructure, and automated delivery pipelines. Currently leading backend architecture and DevOps at **[TECHNATOLIA](https://technatolia.com/)**, building production platforms across .NET, Java / Spring, Python, and containerized Linux / Kubernetes environments.

[LinkedIn](https://www.linkedin.com/in/enescelebi1/) &nbsp;·&nbsp; [Email](mailto:enescelebi222@gmail.com) &nbsp;·&nbsp; [TECHNATOLIA](https://technatolia.com/)

---

## Production Work

### [Linta AI](https://linta.ai/)

Enterprise distributed AI, cybersecurity platform, and cross-platform desktop incident response agent — architected and operated end to end at [TECHNATOLIA](https://technatolia.com/).

<a href="https://linta.ai/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/preview-linta.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/light/preview-linta.webp" />
    <img src="assets/dark/preview-linta.webp" alt="Linta AI — Live Production Workspace" width="100%" />
  </picture>
</a>

- **Distributed Backend & AI Runtime:** Independently scalable monorepo combining an ASP.NET Core (.NET 10 LTS) Web API, .NET 10 AI Orchestration Engine, multi-GPU vLLM router, Python FastAPI hybrid RAG (Qdrant + BM25), MCP tool host, Keycloak OIDC/PKCE, and Redis distributed rate limiting.
- **Defense-in-Depth Guardrails & Desktop Agent:** Three-layer LLM security (Meta Prompt Guard 2 `<15ms` on CPU, Spotlighting nonce RAG isolation, sliding-window streaming token guard) paired with **Linta Desktop** (.NET 10 + Avalonia for Windows, Linux, and macOS), running 19 local triage and remediation tools over SSE with explicit per-action approval cards and reversible encrypted quarantine.
- **DevSecOps Delivery:** Monorepo GitHub Actions (`dorny/paths-filter`, self-hosted Linux matrix runners, Testcontainers PostgreSQL integration tests, Semgrep / Gitleaks / Trivy scans, multi-stage Docker builds, and GHCR semantic release gating).

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/architecture.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/light/architecture.svg" />
  <img src="assets/dark/architecture.svg" alt="Linta AI Distributed Runtime and DevSecOps Release Pipeline" width="100%" />
</picture>

<br />

### [ArkelOps](https://arkelops.com/)

Enterprise zero-waste management platform (AYS) serving web administration and mobile field operations.

<a href="https://arkelops.com/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/preview-arkelops.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/light/preview-arkelops.webp" />
    <img src="assets/dark/preview-arkelops.webp" alt="ArkelOps (AYS) — Enterprise Zero Waste Management Platform" width="100%" />
  </picture>
</a>

- **Backend Architecture & Authorization:** Modular .NET 8 / ASP.NET Core backend (CQRS / MediatR, PostgreSQL, EF Core) implementing hierarchical RBAC across organization, campus, zone, building, and waste-point levels via JWT claims and descendant checks.
- **Field Workflows & Operations:** QR-code field collection and reporting pipelines supporting web admin and Expo mobile clients; managed Linux production infrastructure with Docker Compose, Nginx reverse proxy, and persistent volumes.

<br />

### CityPortal — [Karstayiz](https://karstayiz.org/) & [Rota Iğdır](https://rotaigdir.com/)

White-label city discovery, route planning, and CMS platform engineered for isolated on-premises city deployments.

<p align="center">
  <a href="https://karstayiz.org/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/dark/preview-karstayiz.webp" />
      <source media="(prefers-color-scheme: light)" srcset="assets/light/preview-karstayiz.webp" />
      <img src="assets/dark/preview-karstayiz.webp" alt="Karstayiz — Live CityPortal Deployment for Kars" width="48.8%" />
    </picture>
  </a>&nbsp;&nbsp;<a href="https://rotaigdir.com/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/dark/preview-rotaigdir.webp" />
      <source media="(prefers-color-scheme: light)" srcset="assets/light/preview-rotaigdir.webp" />
      <img src="assets/dark/preview-rotaigdir.webp" alt="Rota Iğdır — Live CityPortal Deployment for Iğdır" width="48.8%" />
    </picture>
  </a>
</p>

- Built with .NET 9 (Vertical Slice Architecture), Next.js 15 (React 19, App Router), PostgreSQL, and isolated Docker / Nginx stacks per city — including dynamic bilingual CMS orchestration and a custom ImageSharp / WebP local media pipeline eliminating third-party storage dependencies.

---

## Experience

**[TECHNATOLIA](https://technatolia.com/)** — Backend Developer, Architecture & DevOps Lead &nbsp;·&nbsp; *Feb 2026 – Present · Istanbul, Türkiye*
- Lead backend architecture, distributed AI infrastructure, and CI/CD / DevSecOps across **Linta AI** (cloud platform + desktop agent), **ArkelOps (AYS)**, and **CityPortal** (**Karstayiz** & **Rota Iğdır**).

**[DpointGroup](https://dpointgroup.com/)** — Backend Developer Intern &nbsp;·&nbsp; *Jul 2025 – Sep 2025 · Barcelona, Spain*
- Built Python backend services and automated marketplace data-extraction pipelines powering real-time price comparison, market intelligence, and franchise evaluation.

**[Özgür Yazılım A.Ş.](https://www.ozguryazilim.com.tr/)** — Software Engineering Intern (Tekir Talent Management) &nbsp;·&nbsp; *Jul 2024 – Sep 2024 · Türkiye*
- Delivered production features across 7 enterprise HR modules (Java, Spring Boot, Telve, MongoDB), migrated catalog structures to `ValueStore`, authored Karate & JUnit integration tests, and resolved GitLab CI/CD, Jenkins, and LDAP pipeline issues.

---

## Selected Open-Source Projects

| Project | Focus | Stack |
| :--- | :--- | :--- |
| [**Banking-System-SagaPattern-With-FraudService**](https://github.com/enescelebii/Banking-System-SagaPattern-With-FraudService) | Saga orchestration, compensating transactions & real-time fraud detection | Java, Spring Boot, Kafka, Redis, Docker |
| [**Home-Energy-Tracker-with-MicroServices**](https://github.com/enescelebii/Home-Energy-Tracker-with-MicroServices) | 6-service telemetry ingestion, alerting & Spring AI (Ollama) insights | Java 21, Kafka KRaft, Spring AI, Docker |
| [**kafka-high-throughput-lab**](https://github.com/enescelebii/kafka-high-throughput-lab) | Producer throughput, partition parallelism & consumer lag benchmarks | Java, Apache Kafka, Prometheus |
| [**Microservices-with-Kubernetes-and-Angular**](https://github.com/enescelebii/Microservices-with-Kubernetes-and-Angular) | Cloud-native K8s deployment, Keycloak OIDC & Grafana / Tempo / Loki | Spring Cloud, Kubernetes, OpenTelemetry |
| [**Spring-Security-JWT-Asymmetric-Encryption**](https://github.com/enescelebii/Spring-Security-JWT-Asymmetric-Encryption) | RSA public/private key JWT auth with GitHub Actions & Oracle VPS deploy | Spring Security 6, RSA, Docker, CI/CD |
| [**microservice-e-commerce-app**](https://github.com/enescelebii/microservice-e-commerce-app) | DDD bounded contexts, API Gateway, Eureka, Keycloak & Zipkin tracing | Spring Cloud, PostgreSQL, MongoDB, Zipkin |

---

## Technical Stack

| Domain | Technologies |
| :--- | :--- |
| **Backend & Architecture** | C# / .NET 8–10 LTS · Java / Spring Boot & Cloud · Python / FastAPI · CQRS / MediatR · Vertical Slice · REST / SSE |
| **Distributed & AI Infra** | Apache Kafka (KRaft) · Redis / DragonflyDB · MCP · Multi-GPU vLLM · Qdrant · API Gateway / Eureka |
| **DevOps, Cloud & Security** | Docker · Kubernetes · GitHub Actions · GitLab CI · Nginx · Linux · Keycloak OIDC · Semgrep / Trivy / Gitleaks |
| **Data & Observability** | PostgreSQL · MongoDB · MySQL · EF Core / JPA · Testcontainers · Prometheus / Grafana · OpenTelemetry / Zipkin |

<br />

<sub><b>Education:</b> B.Sc. Computer Engineering, Karabük University (2021–2026, GPA 3.17) &nbsp;·&nbsp; <b>Current Focus:</b> CKA (Certified Kubernetes Administrator) &amp; Go for cloud-native tooling.</sub>
