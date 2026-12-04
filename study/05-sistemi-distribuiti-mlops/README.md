# Capitolo 05 · Distributed Systems, MLOps e Backend

[Roadmap](../README.md) · [Registro](../progress.md) · [Test di verifica](tests.md) · [Domande da colloquio](interview.md)

| Settimana | Argomento | Verifica |
| --- | --- | --- |
| 17 | [Backend avanzato](#settimana-17) | [Test 17](tests.md#test-17) |
| 18 | [Distributed systems](#settimana-18) | [Test 18](tests.md#test-18) |
| 19 | [MLOps e LLMOps](#settimana-19) | [Test 19](tests.md#test-19) |

<a name="settimana-17"></a>

## Settimana 17 — Backend avanzato

**Argomenti**

GIL, threading, multiprocessing, asyncio, ASGI, FastAPI, REST/gRPC/WebSocket, pooling, caching, backpressure, testing.

**Laboratorio**

Implementa API streaming con timeout, cancellation e limite di concorrenza.

**Interview (EN)**

How do you handle backpressure in a streaming API?

**Fonti essenziali**

- [Python asyncio](https://docs.python.org/3/library/asyncio.html)

**Approfondimenti**

- [FastAPI](https://fastapi.tiangolo.com/)
- [gRPC](https://grpc.io/docs/)

[Apri il test della settimana 17](tests.md#test-17).

<a name="settimana-18"></a>

## Settimana 18 — Distributed systems

**Argomenti**

Kafka, RabbitMQ, Service Bus, replica, sharding, CAP, consistenza, retry, idempotency, circuit breaker, DDP/FSDP/ZeRO, tensor/pipeline/expert parallelism.

**Laboratorio**

Disegna servizio distribuito con failure modes; simula retry e duplicati.

**Interview (EN)**

How do you scale GPU inference under bursty traffic?

**Fonti essenziali**

- [MIT 6.5840 Distributed Systems](https://pdos.csail.mit.edu/6.824/)

**Approfondimenti**

- [Kafka documentation](https://kafka.apache.org/documentation/)
- [PyTorch distributed](https://pytorch.org/docs/stable/distributed.html)

[Apri il test della settimana 18](tests.md#test-18).

<a name="settimana-19"></a>

## Settimana 19 — MLOps e LLMOps

**Argomenti**

Docker, Kubernetes, GPU scheduling, IaC, CI/CD, model registry, MLflow, versioning, canary, OpenTelemetry, drift, cost.

**Laboratorio**

Containerizza il servizio; aggiungi tracing, test di carico e rollback documentato.

**Interview (EN)**

How would you monitor and safely roll out a model update?

**Fonti essenziali**

- [OpenTelemetry](https://opentelemetry.io/docs/)

**Approfondimenti**

- [Kubernetes](https://kubernetes.io/docs/)
- [MLflow](https://mlflow.org/docs/latest/)

[Apri il test della settimana 19](tests.md#test-19).

## Deliverable e verifica

LLM serving platform: API containerizzata, coda o controllo concorrenza, load test, tracing, diagramma e runbook.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
