<picture>
  <source media="(max-width: 649px) and (prefers-color-scheme: dark), (min-width: 768px) and (max-width: 991px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-narrow-dark.svg">
  <source media="(max-width: 649px), (min-width: 768px) and (max-width: 991px)" srcset="assets/profile/hero-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-wide-dark.svg">
  <img src="assets/profile/hero-wide-light.svg" width="100%" alt="Enes Çelebi, Backend and DevOps Engineer. Open to work. Istanbul, Türkiye.">
</picture>

<p align="center">
  <a href="mailto:enescelebi222@gmail.com"><b>Email me</b></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/enescelebi1/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="#products">Products</a> &nbsp;·&nbsp;
  <a href="#projects">Projects</a>
</p>

I lead backend architecture and DevOps at [TECHNATOLIA](https://technatolia.com/), where I work on an AI security assistant, a waste management platform and two city guides. I design the APIs and data models, then own the pipelines and Linux servers they run on. I'm open to **backend and DevOps roles**.

## Experience

### Backend Developer, Architecture & DevOps Lead · [TECHNATOLIA](https://technatolia.com/)
*Feb 2026 – present · Istanbul, Türkiye*

- Lead backend design and production releases for Linta AI, ArkelOps and CityPortal.
- Built the ArkelOps permission model, which limits each manager to their own organization, campus, zone, building or waste point.
- Designed CityPortal so that each city runs on its own database, media storage and Docker stack.
- Run CI/CD with GitHub Actions on self-hosted Linux runners, including integration tests and security scans before release.

### Backend Developer Intern · [DpointGroup](https://dpointgroup.com/)
*Jul 2025 – Sep 2025 · Barcelona, Spain*

- Built Python services that collect marketplace data and compare prices across sellers.
- Integrated external data sources used for pricing, franchise and market expansion research.

### Software Engineering Intern · [Özgür Yazılım](https://www.ozguryazilim.com.tr/urun/tekir-yetenek-yonetim-sistemi/)
*Jul 2024 – Sep 2024 · Türkiye*

- Shipped features across seven areas of Tekir, an open source HR platform built with Java, Spring Boot and MongoDB.
- Moved its catalog data to a new storage model, updating the endpoints and seed data that depended on it.
- Wrote Karate and JUnit tests, and fixed GitLab CI, Jenkins and LDAP pipeline failures.

## Products

### <img src="assets/v1/logos/linta.svg" width="22" alt=""> [Linta AI](https://linta.ai/)
**Cybersecurity assistant for the web, mobile and Windows desktop.** It researches CVEs, checks suspicious links and emails, and reviews code. I separated document search from GPU inference so each can scale on its own. I also built the desktop agent's approval flow: it asks before every local action, and quarantined files can be restored.

`.NET 10` `FastAPI` `vLLM` `Qdrant` `Keycloak` `Redis` `Avalonia`

<picture>
  <source media="(max-width: 649px) and (prefers-color-scheme: dark), (min-width: 768px) and (max-width: 991px) and (prefers-color-scheme: dark)" srcset="assets/profile/architecture-narrow-dark.svg">
  <source media="(max-width: 649px), (min-width: 768px) and (max-width: 991px)" srcset="assets/profile/architecture-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/architecture-wide-dark.svg">
  <img src="assets/profile/architecture-wide-light.svg" width="100%" alt="Linta AI architecture. A request passes through Keycloak and Redis, the .NET 10 API and guardrails to vLLM and Qdrant. A change passes through path filtering, Testcontainers, security scans and Docker images before Linux production.">
</picture>

### <img src="assets/v1/logos/arkel.svg" width="22" alt=""> [ArkelOps](https://arkelops.com/)
**Waste management for campuses and organizations.** Field teams scan QR codes to record collections, and managers see the results in reports for the locations they are responsible for.

`.NET 8` `ASP.NET Core` `EF Core` `PostgreSQL` `Docker` `Nginx`

### CityPortal: [Karstayız](https://karstayiz.org/) and [Rota Iğdır](https://rotaigdir.com/)
**One self-hosted city guide platform, live in Kars and Iğdır.** Visitors can explore places on a map and plan their own routes. Editors can update that content without a software release. Images are processed and stored locally, so no outside media service is needed.

`.NET 9` `Next.js 15` `React 19` `PostgreSQL` `ImageSharp` `Docker`

## Skills

- **Backend:** C# / ASP.NET Core, Java / Spring Boot, Python / FastAPI<br>
  <sub>Used in: Linta AI, ArkelOps, Tekir, DpointGroup</sub>
- **Data and messaging:** PostgreSQL, Redis, Kafka, MongoDB, MySQL<br>
  <sub>Used in: ArkelOps, Linta AI, Tekir, Banking System</sub>
- **Delivery:** Docker, GitHub Actions, GitLab CI, Linux, Nginx, Kubernetes<br>
  <sub>Used in: Linta AI, ArkelOps, Tekir; Kubernetes in a personal project</sub>
- **Security:** Keycloak / OIDC, JWT with RSA, role-based access, Semgrep, Trivy<br>
  <sub>Used in: Linta AI, ArkelOps, Spring Security JWT</sub>
- **AI systems:** vLLM, Qdrant, hybrid RAG, MCP, Spring AI<br>
  <sub>Used in: Linta AI, Home Energy Tracker</sub>
- **Monitoring:** Prometheus, Grafana, OpenTelemetry, Zipkin<br>
  <sub>Used in: Home Energy Tracker, Microservices on Kubernetes, E-Commerce Microservices</sub>

## Projects

**[Banking System](https://github.com/enescelebii/Banking-System-SagaPattern-With-FraudService)** · Money transfers across separate services. Suspicious transfers need a one-time code; if the code is wrong or expires, the sender is refunded automatically.<br>
`Java` `Spring Boot` `Kafka` `Redis` `MySQL`

**[Home Energy Tracker](https://github.com/enescelebii/Home-Energy-Tracker-with-MicroServices)** · Six services that collect meter readings, send alerts for high usage and suggest savings with a local language model.<br>
`Java 21` `Kafka` `InfluxDB` `Spring AI` `Grafana`

**[Kafka High Throughput Lab](https://github.com/enescelebii/kafka-high-throughput-lab)** · A local load test that moved 1 million messages in about 6 seconds and finished with no consumer lag.<br>
`Java` `Kafka` `Prometheus`

**[Spring Security JWT](https://github.com/enescelebii/Spring-Security-JWT-Asymmetric-Encryption)** · Login API that signs tokens with an RSA private key and verifies them with the public key. GitHub Actions deploys it to a cloud server.<br>
`Spring Security` `PostgreSQL` `Docker` `GitHub Actions`

<details>
<summary><b>More projects</b></summary>
<br>

- **[E-Commerce Microservices](https://github.com/enescelebii/microservice-e-commerce-app)**: orders, payments and notifications, traced from end to end with Zipkin.
- **[Microservices on Kubernetes](https://github.com/enescelebii/Microservices-with-Kubernetes-and-Angular)**: a tutorial-based shop, deployed to a local cluster with Keycloak, Kafka and Grafana.

</details>

## Education

**B.Sc. Computer Engineering**, Karabük University · 2021–2026 · GPA 3.17 / 4.00<br>
**Languages:** Turkish (native), English (B2)<br>
**Learning now:** Kubernetes administration (CKA), then Go

---

<p align="center">
  Hiring for backend or DevOps? <a href="mailto:enescelebi222@gmail.com"><b>enescelebi222@gmail.com</b></a>
</p>
