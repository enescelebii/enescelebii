<picture>
  <source media="(max-width: 649px) and (prefers-color-scheme: dark), (min-width: 768px) and (max-width: 991px) and (prefers-color-scheme: dark)" srcset="assets/profile/harbour-narrow-dark.svg">
  <source media="(max-width: 649px), (min-width: 768px) and (max-width: 991px)" srcset="assets/profile/harbour-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/harbour-wide-dark.svg">
  <img src="assets/profile/harbour-wide-light.svg" width="100%" alt="Enes Çelebi, Backend and DevOps Engineer. A harbour crane in Istanbul loads Linta AI, ArkelOps and CityPortal onto a container ship named Production.">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/enescelebi1/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="mailto:enescelebi222@gmail.com"><b>Email</b></a> &nbsp;·&nbsp;
  <a href="#experience">Experience</a> &nbsp;·&nbsp;
  <a href="#projects">Projects</a>
</p>

I lead backend architecture and DevOps at TECHNATOLIA. I design the APIs and data models, then own the pipelines, containers and Linux servers they run on. My focus is moving further into **DevOps and platform engineering**, and I'm open to roles there and in backend.

## Experience

<picture>
  <source media="(max-width: 649px) and (prefers-color-scheme: dark), (min-width: 768px) and (max-width: 991px) and (prefers-color-scheme: dark)" srcset="assets/profile/voyage-narrow-dark.svg">
  <source media="(max-width: 649px), (min-width: 768px) and (max-width: 991px)" srcset="assets/profile/voyage-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/voyage-wide-dark.svg">
  <img src="assets/profile/voyage-wide-light.svg" width="100%" alt="Map of the Mediterranean. 2024 Özgür Yazılım in Türkiye, 2025 DpointGroup in Barcelona, 2026 to now TECHNATOLIA in Istanbul.">
</picture>

### [TECHNATOLIA](https://technatolia.com/)
<sub>Feb 2026 – present · Istanbul</sub>

- Lead backend architecture and production releases for Linta AI, ArkelOps and CityPortal.
- Run CI/CD with GitHub Actions on self-hosted Linux runners. Integration tests and security scans come before every release.
- Separated Linta AI's GPU inference from its document search, so each one scales on its own.
- Designed CityPortal so every city gets its own database, media storage and Docker stack.
- Built the ArkelOps permission model, which limits each manager to their own organization, campus, zone or building.

### [DpointGroup](https://dpointgroup.com/)
<sub>Jul 2025 – Sep 2025 · Barcelona</sub>

- Built Python services that collect marketplace data and compare prices across sellers.
- Connected the outside data sources used for pricing, franchise and market expansion research.

### [Özgür Yazılım](https://www.ozguryazilim.com.tr/urun/tekir-yetenek-yonetim-sistemi/)
<sub>Jul 2024 – Sep 2024 · Türkiye</sub>

- Fixed GitLab CI, Jenkins and LDAP pipeline failures for Tekir, an open source HR platform.
- Shipped features across seven areas of the product with Java, Spring Boot and MongoDB.
- Moved its catalog data to a new storage model and covered the change with Karate and JUnit tests.

## How I ship

The delivery and request paths behind Linta AI. A build that fails the security scan never reaches production.

<picture>
  <source media="(max-width: 649px) and (prefers-color-scheme: dark), (min-width: 768px) and (max-width: 991px) and (prefers-color-scheme: dark)" srcset="assets/profile/pipeline-narrow-dark.svg">
  <source media="(max-width: 649px), (min-width: 768px) and (max-width: 991px)" srcset="assets/profile/pipeline-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pipeline-wide-dark.svg">
  <img src="assets/profile/pipeline-wide-light.svg" width="100%" alt="How a change ships: commit, test with Testcontainers, scan with Semgrep and Trivy, package as Docker images, release on self-hosted Linux runners. How a request is served: client, Keycloak and Redis, .NET 10 API, guardrails, then vLLM and Qdrant.">
</picture>

### In production

<img src="assets/v1/logos/linta.svg" width="18" alt=""> **[Linta AI](https://linta.ai/)** · Cybersecurity assistant for web, mobile and Windows. It researches CVEs, checks suspicious links and reviews code.<br>
<sub>.NET 10 · FastAPI · vLLM · Qdrant · Keycloak · Redis</sub>

<img src="assets/v1/logos/arkel.svg" width="18" alt=""> **[ArkelOps](https://arkelops.com/)** · Waste management for campuses. Field teams scan QR codes, and managers see reports for their own locations.<br>
<sub>.NET 8 · PostgreSQL · Docker · Nginx</sub>

**CityPortal: [Karstayız](https://karstayiz.org/) and [Rota Iğdır](https://rotaigdir.com/)** · One self-hosted city guide platform, live in two cities.<br>
<sub>.NET 9 · Next.js · PostgreSQL · Docker</sub>

## Toolbox

<picture>
  <source media="(max-width: 649px) and (prefers-color-scheme: dark), (min-width: 768px) and (max-width: 991px) and (prefers-color-scheme: dark)" srcset="assets/profile/yard-narrow-dark.svg">
  <source media="(max-width: 649px), (min-width: 768px) and (max-width: 991px)" srcset="assets/profile/yard-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/yard-wide-dark.svg">
  <img src="assets/profile/yard-wide-light.svg" width="100%" alt="Ship: Docker, Kubernetes, GitHub Actions, GitLab CI, Linux, Nginx. Observe: Prometheus, Grafana, OpenTelemetry, Zipkin. Build: ASP.NET Core, Spring Boot, FastAPI, C#, Java, Python. Store: PostgreSQL, Kafka, Redis, MongoDB, Qdrant. Secure: Keycloak, Trivy, Semgrep, RSA JWT. Learning next: CKA, then Go.">
</picture>

## Projects

**[Microservices on Kubernetes](https://github.com/enescelebii/Microservices-with-Kubernetes-and-Angular)** · A course-based shop that I deploy to a local cluster, with metrics, logs and traces in Grafana.<br>
<sub>Kubernetes · Kafka · Keycloak · Prometheus · Loki · Tempo</sub>

**[Spring Security JWT](https://github.com/enescelebii/Spring-Security-JWT-Asymmetric-Encryption)** · Login API with RSA-signed tokens. GitHub Actions tests it, builds the Docker image and deploys it to a server over SSH.<br>
<sub>GitHub Actions · Docker · Spring Security · PostgreSQL</sub>

**[Banking System](https://github.com/enescelebii/Banking-System-SagaPattern-With-FraudService)** · Money transfers across separate services. Suspicious ones need a one-time code, and failed ones are refunded automatically.<br>
<sub>Spring Boot · Kafka · Redis · MySQL</sub>

**[Kafka High Throughput Lab](https://github.com/enescelebii/kafka-high-throughput-lab)** · A local load test that moved 1 million messages in about 6 seconds and finished with no consumer lag.<br>
<sub>Java · Kafka · Prometheus</sub>

**[Home Energy Tracker](https://github.com/enescelebii/Home-Energy-Tracker-with-MicroServices)** · Six services that collect meter readings, alert on high usage and suggest savings with a local language model.<br>
<sub>Java 21 · Kafka · InfluxDB · Spring AI · Grafana</sub>

---

<p align="center">
  B.Sc. Computer Engineering, Karabük University · Turkish (native), English (B2)<br>
  Hiring for DevOps or backend? <a href="mailto:enescelebi222@gmail.com"><b>enescelebi222@gmail.com</b></a>
</p>
