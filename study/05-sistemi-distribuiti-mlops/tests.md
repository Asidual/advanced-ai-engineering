# Test di verifica · Capitolo 05

[Capitolo](README.md) · [Registro](../progress.md) · [Domande da colloquio](interview.md)

Spunta i passaggi dopo aver eseguito la prova. Nel registro collega l’output, la configurazione e gli eventuali casi falliti. Quando un limite hardware blocca una misura, annotalo con lo stato effettivo.

<a name="test-17"></a>

## Test 17 · Streaming sotto carico (locale)

[Argomenti e fonti · Backend avanzato](README.md#settimana-17)

- [ ] **Esegui** · Esponi una API streaming con un generatore sintetico. Simula client lento, timeout, disconnessione e richieste oltre il limite di concorrenza.
- [ ] **Verifica** · La coda rimane entro il limite configurato. La cancellazione rilascia lo slot, il timeout termina la richiesta e il server accetta una richiesta successiva.
- [ ] **Salva** · Test di integrazione locale, timeout e limiti configurati.

<a name="test-18"></a>

## Test 18 · Retry e idempotenza (locale)

[Argomenti e fonti · Distributed systems](README.md#settimana-18)

- [ ] **Esegui** · Usa un worker di prova e ripeti due volte lo stesso identificativo simulando un errore transitorio e un duplicato dopo il completamento.
- [ ] **Verifica** · Si osserva un solo effetto persistente per identificativo. I retry rispettano il budget e un errore persistente raggiunge uno stato terminale osservabile.
- [ ] **Salva** · Test locale, diagramma di stato e trace dei tentativi.

<a name="test-19"></a>

## Test 19 · Rollout e rollback (locale)

[Argomenti e fonti · MLOps e LLMOps](README.md#settimana-19)

- [ ] **Esegui** · Avvia il servizio containerizzato, genera traffico di test, attiva una nuova versione simulata che fallisce il health check ed esegui il rollback.
- [ ] **Verifica** · Le richieste di prova generano trace correlabili. Dopo il rollback, lo smoke test risponde con la versione attesa. Registra il tempo di ripristino.
- [ ] **Salva** · Manifest, trace e runbook con i comandi usati.
