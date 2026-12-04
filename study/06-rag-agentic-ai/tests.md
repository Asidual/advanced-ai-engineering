# Test di verifica · Capitolo 06

[Capitolo](README.md) · [Registro](../progress.md) · [Domande da colloquio](interview.md)

Spunta i passaggi dopo aver eseguito la prova. Nel registro collega l’output, la configurazione e gli eventuali casi falliti. Quando un limite hardware blocca una misura, annotalo con lo stato effettivo.

<a name="test-20"></a>

## Test 20 · Retrieval offline

[Argomenti e fonti · Advanced RAG](README.md#settimana-20)

- [ ] **Esegui** · Valuta dense retrieval e hybrid con rerank sulle stesse query etichettate. Mantieni invariati corpus, split e metrica definita prima dell'esecuzione.
- [ ] **Verifica** · Verifica Recall@K o MRR a mano su un esempio. Esegui entrambe le configurazioni sullo stesso set e annota almeno due casi con risultati diversi o un limite del set.
- [ ] **Salva** · Query e rilevanze pubblicabili, run grezze e analisi degli errori.

<a name="test-21"></a>

## Test 21 · Controlli di un agente locale

[Argomenti e fonti · Agentic systems](README.md#settimana-21)

- [ ] **Esegui** · Usa tool fittizi e dati innocui per simulare timeout, risposta malformata e documento con istruzioni inattese. Definisci prima l'esito consentito per ogni caso.
- [ ] **Verifica** · I test dimostrano che l'agente mostra un errore gestito o chiede revisione quando previsto. Il trace identifica lo stato raggiunto e i tool effettivamente chiamati.
- [ ] **Salva** · Fixture locali, matrice di esiti attesi e log anonimizzati.
