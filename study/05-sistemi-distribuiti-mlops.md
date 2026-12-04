# 05 — Distributed Systems, MLOps e Backend

[Torna alla roadmap](README.md) · [Avanzamento](progress.md)

<a name="settimana-17"></a>

## Settimana 17 — Backend avanzato

**Studia**

GIL, threading, multiprocessing, asyncio, ASGI, FastAPI, REST/gRPC/WebSocket, pooling, caching, backpressure, testing.

**Laboratorio**

Implementa API streaming con timeout, cancellation e limite di concorrenza.

**Interview (EN)**

How do you handle backpressure in a streaming API?

**Materiali di riferimento**

- [Python asyncio](https://docs.python.org/3/library/asyncio.html)
- [FastAPI](https://fastapi.tiangolo.com/)
- [gRPC](https://grpc.io/docs/)

<a name="settimana-18"></a>

## Settimana 18 — Distributed systems

**Studia**

Kafka, RabbitMQ, Service Bus, replica, sharding, CAP, consistenza, retry, idempotency, circuit breaker, DDP/FSDP/ZeRO, tensor/pipeline/expert parallelism.

**Laboratorio**

Disegna servizio distribuito con failure modes; simula retry e duplicati.

**Interview (EN)**

How do you scale GPU inference under bursty traffic?

**Materiali di riferimento**

- [Kafka documentation](https://kafka.apache.org/documentation/)
- [MIT 6.5840 Distributed Systems](https://pdos.csail.mit.edu/6.824/)
- [PyTorch distributed](https://pytorch.org/docs/stable/distributed.html)

<a name="settimana-19"></a>

## Settimana 19 — MLOps e LLMOps

**Studia**

Docker, Kubernetes, GPU scheduling, IaC, CI/CD, model registry, MLflow, versioning, canary, OpenTelemetry, drift, cost.

**Laboratorio**

Containerizza il servizio; aggiungi tracing, test di carico e rollback documentato.

**Interview (EN)**

How would you monitor and safely roll out a model update?

**Materiali di riferimento**

- [Kubernetes](https://kubernetes.io/docs/)
- [MLflow](https://mlflow.org/docs/latest/)
- [OpenTelemetry](https://opentelemetry.io/docs/)

## Deliverable e verifica

LLM serving platform: API containerizzata, coda o controllo concorrenza, load test, tracing, diagramma e runbook.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
