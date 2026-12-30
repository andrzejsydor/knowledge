---
tags:
  - Knowledge
  - Java
  - AWS
  - Architecture
  - Kubernetes
  - Kafka
  - Security
  - AI
---

# Engineering Knowledge Base

---
- [Summary](#summary)
- [Topic Map](#topic-map)
- [Tools](#tools)
- [Development & Architecture](#development--architecture)
- [Repositories](#repositories)
- [Tips & Problems](#tips--problems)
- [External Resources](#external-resources)
- [Courses](#courses)
- [Engineering Blogs](#engineering-blogs)
- [Communities](#communities)
- [Obsidian Tags](#obsidian-tags)
---

## Summary

Curated, GitHub- and Obsidian-compatible engineering knowledge base maintained by a Senior Java & AWS Engineer. Notes focus on concise cheatsheets, architecture trade-offs, cloud-native systems, application security, AI engineering, and practical day-to-day references.

## Topic Map

| Area | Notes |
| --- | --- |
| **Java, JVM & Spring** | [Java](./dev/Java.md), [JVM](./dev/jvm.md), [Garbage Collectors](./dev/jvm-garbage-collectors.md), [Spring](./dev/Spring.md), [Spring Security / OAuth2 / JWT](./dev/Spring_Security_OAuth2_JWT.md), [Spring Session](./dev/Spring_Session.md), [Hibernate](./dev/Hibernate.md), [SQL Mapping Frameworks](./dev/java-sql-mapping-frameworks.md), [API Versioning](./dev/API_Versioning.md), [Okta](./dev/OKTA.md) |
| **Architecture & System Design** | [Architecture](./Architecture/Architecture.md), [Basics](./Architecture/Basic.md), [DDD](./Architecture/DDD.md), [CQRS](./Architecture/CQRS.md), [Patterns](./Architecture/Pattern.md), [Human-Friendly IDs](./Architecture/Human-Friendly-IDs.md), [Microservices](./Microservices.md), [System Design](./System-Design/System_Design.md), [Design Patterns](./design-pattern/Design_Pattern.md), [Messaging Patterns](./design-pattern/Messaging_Patterns.md), [Saga](./design-pattern/Saga.md) |
| **Cloud, Containers & Messaging** | [AWS](./AWS/AWS.md), [Kubernetes](./Kubernetes/Kubernetes.md), [K8s Services](./Kubernetes/Kubernetes_Services.md), [Helm](./Kubernetes/Helm/Helm.md), [CKAD Notes](./Kubernetes/ckad/README.md), [Docker](./dev/Docker.md), [Kafka](./Kafka/README.md), [Kafka vs RabbitMQ](./Kafka/Kafka_vs_RabbitMQ.md), [Kafka vs Redis Streams](./Kafka/Kafka_vs_Redis_Streams.md), [Pulsar & Messaging](./Kafka/apache-pulsar-and-messaging-platforms.md) |
| **Security, Databases & Quality** | [Security](./SECURITY.md), [Databases](./Databases.md), [SQL vs NoSQL](./SQL_vs_NoSQL.md), [Performance](./Performance.md), [Testing](./TESTS.md) |
| **AI & Engineering Tooling** | [AI Notes](./AI.md), [MCP vs RAG vs AI Agents](./AI/mcp-vs-rag-vs-ai-agents.md), [Git](./dev/git.md), [IntelliJ](./dev/IntelliJ/IntelliJ.md), [Terminal](./Terminal/Terminal.md), [MacOS](./MacOS.md), [Obsidian & Markdown](./HELP/Obsidian.md), [Books](./BOOKS.md), [Awesome Lists](./AWESOME.md), [Problems](./Problems.md) |

## Tools

- [PlantUML](https://plantuml.com/download)
- [NoSQLBooster](https://nosqlbooster.com)
- [MobaXterm](https://mobaxterm.mobatek.net/)
- [Postman](https://www.postman.com/)
- [requestly](https://requestly.com/)
- [httpie](https://httpie.io/)
- [SoapUI](https://www.soapui.org/downloads/soapui/)
- [JMeter](https://jmeter.apache.org/)
- [Locust](https://locust.io/)
- [CATS](https://github.com/andrzejsydor/cats) - OpenAPI REST API fuzzer and negative testing tool. Run thousands of self-healing API tests within minutes with no coding effort.
- [JProfiler](https://www.ej-technologies.com/products/jprofiler/overview.html)
- [Structurizr](https://structurizr.com/pricing)
- [JRebel](https://www.jrebel.com/)

### Visual Studio Code

- [GitLens](https://gitlens.amod.io/)
- [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
- [DevPod](https://devpod.sh/)

### Online

- [Structurizr](https://structurizr.com/)

### Code Quality

- [checkstyle](https://checkstyle.sourceforge.io/)
- [ArchUnit](https://www.archunit.org/)
- [modernizer-maven-plugin](https://github.com/gaul/modernizer-maven-plugin)
- [SpotBugs (a new FindBugs)](https://spotbugs.github.io/)
- [PMD](https://pmd.github.io/)
- [JaCoCo](https://www.jacoco.org/)
- [mutation testing](https://pitest.org/)

## Development & Architecture

- [Basic](./Architecture/Basic.md)
- [Architecture](./Architecture/Architecture.md)
- [Human-Friendly IDs](./Architecture/Human-Friendly-IDs.md)

### Dev Roadmaps

- [developer-roadmap](https://github.com/andrzejsydor/developer-roadmap)
- [Spring Boot Developer](https://roadmap.sh/spring-boot)
- [Backend Developer](https://roadmap.sh/backend)
- [AWS Roadmap](https://roadmap.sh/aws)

### Microservices

#### Resilience

[Resilience Patterns](https://github.com/resilience4j/resilience4j#4-resilience-patterns)

| Name | Mechanism | Explanation |
| --- | --- | --- |
| Retry | Attempts a failed operation again | Transient errors may resolve on their own after a short delay. |
| Circuit Breaker | Temporarily stops triggering failing calls | Prevents exhausted resources by failing fast instead of waiting on an overwhelmed system. |
| Rate Limiter | Restricts the number of incoming requests | Controls incoming requests to avoid overloading the system. |
| Time Limiter | Caps how long an operation can run | If it takes too long, the chance of success diminishes, so waiting further is impractical. |
| Bulkhead | Separates resources into independent pools | One service failure won’t spill over into other areas, improving overall resilience. |
| Cache | Stores results of past successful calls | Reuses outcomes for repeated or similar requests, reducing duplicate processing. |
| Fallback | Provides an alternative response | Even with failures, having a plan for a substitute solution helps maintain functionality. |

- [Kafka & Messaging](./Kafka/README.md)

### Dev Tools

- [togglz - Feature Flags for the Java platform](https://www.togglz.org/)
- [openfeature](https://openfeature.dev)
- [jOOQ](https://www.jooq.org/)

#### Observability Stack Tools

- [OpenTelemetry](https://opentelemetry.io/) - for tracing, with an OTEL collector container running locally to route data to various tools.
- [Jaeger](https://www.jaegertracing.io/) - for visualizing traces
- [Micrometer](https://micrometer.io/) - for collecting metrics
- [Prometheus](https://prometheus.io/) - for saving metrics
- [Grafana](https://grafana.com/oss/) - for visualizing metrics

## Repositories

- [log-captor](https://github.com/Hakky54/log-captor)

## Tips & Problems

### zip with encrypt

```sh
zip -er directory output
zip -r -e output.zip /path/to/folder/
```

#### unzip

```sh
zip -r -e -P 'YOUR_PASSWORD_HERE' output.zip /path/to/folder/
```

### curl: Unknown error

[curl: Unknown error (0x80092012) - The revocation function was unable to check revocation for the certificate](https://stackoverflow.com/questions/54938026/)

```bash
curl "https://www.example.com" --ssl-no-revoke -x 127.0.0.1:8081
```

### How to check user id & group id?

```bash
cat /etc/passwd
cat /etc/group
```

### MySQL Docker backup & restore

```bash
docker exec CONTAINER /usr/bin/mysqldump -u root --password=root DATABASE > backup.sql
```

```bash
cat backup.sql | docker exec -i CONTAINER /usr/bin/mysql -u root --password=root DATABASE
```

### Check processor (MacOS)

```bash
sysctl -a | grep brand_string
sysctl -a | grep Processor
```

## External Resources

- [JavaMagazine](https://blogs.oracle.com/javamagazine)
- [java-developer-roadmap](https://github.com/s4kibs4mi/java-developer-roadmap)
- [BigO Notation](https://bigocheatsheet.io/)
- [bigocheatsheet.com](https://bigocheatsheet.com/)
- [Web Developer RoadMap](https://github.com/kamranahmedse/developer-roadmap)
- [Web Development Resources](https://github.com/markodenic/web-development-resources)
- [Tech Interview Handbook](https://github.com/yangshun/tech-interview-handbook)
- [Java Concurrency Patterns and Features](https://github.com/LeonardoZ/java-concurrency-patterns)
- [List of Free Learning Resources In Many Languages](https://github.com/EbookFoundation/free-programming-books)
- [The Twelve-Factor App](https://12factor.net/)

### Other

- [architecture-antipatterns.tech](https://architecture-antipatterns.tech/)
- [javascript-algorithms](https://github.com/trekhleb/javascript-algorithms)
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
- [cheatsheet-kubernetes-A4](https://github.com/dennyzhang/cheatsheet-kubernetes-A4)
- [JHipster](https://github.com/jhipster)

#### Free Blog Services

- [weebly](https://www.weebly.com/)
- [Blogger](https://www.blogger.com/)

## Courses

- [Patoarchitekci](https://patoarchitekci.io/)
- [Developer to Architect](https://www.developertoarchitect.com/)
- [90DaysOfDevOps](https://github.com/MichaelCade/90DaysOfDevOps)
- [@ByteByteGo](https://www.youtube.com/@ByteByteGo)
- [@ByteMonk](https://www.youtube.com/@ByteMonk)
- [Trainingportal Linuxfoundation](https://trainingportal.linuxfoundation.org/)

## Engineering Blogs

- [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/)
- [stripe](https://stripe.com/blog)
- [slack engineering](https://slack.engineering/)
- [Discord Blog](https://discord.com/category/engineering)
- [LinkedIn Engineering Blog](https://www.linkedin.com/blog/engineering)
- [Engineering at Meta](https://engineering.fb.com/)
- [The Cloudflare Blog](https://blog.cloudflare.com/tag/developers)
- [The Netflix Tech Blog](https://netflixtechblog.com/)

## Communities

- jvm-poland.slack.com
- kubernetes.slack.com
- techstudyslack.slack.com
- tutorialsdojo.slack.com
- cloud-native.slack.com
- tech-leaders-hq.slack.com

## Obsidian Tags

<details>
<summary>Obsidian Dataview query (tags overview)</summary>

```dataview
TABLE WITHOUT ID (tag + "(" + length(rows.file.link) + ")") AS Tags, join(rows.file.folder) AS Folder,
join(rows.file.link, ", ") AS Files
FROM ""
WHERE file.tags FLATTEN file.tags AS tag
GROUP BY tag
SORT length(rows.file.link) DESC
```

</details>
