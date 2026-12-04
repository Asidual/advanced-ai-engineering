# Test di verifica · Capitolo 02

[Capitolo](README.md) · [Registro](../progress.md) · [Domande da colloquio](interview.md)

Spunta i passaggi dopo aver eseguito la prova. Nel registro collega l’output, la configurazione e gli eventuali casi falliti. Quando un limite hardware blocca una misura, annotalo con lo stato effettivo.

<a name="test-05"></a>

## Test 05 · Tokenizer BPE

[Argomenti e fonti · Tokenizzazione ed embedding](README.md#settimana-05)

- [ ] **Esegui** · Addestra il tokenizer su un corpus fisso. Prepara esempi separati in italiano, inglese e codice, includendo punteggiatura e caratteri accentati.
- [ ] **Verifica** · Il round trip segue la normalizzazione dichiarata. La tokenizzazione è deterministica a parità di configurazione. Il report riporta token per esempio e almeno un caso anomalo.
- [ ] **Salva** · Corpus o riferimento con licenza, configurazione e tabella dei token.

<a name="test-06"></a>

## Test 06 · Causal attention

[Argomenti e fonti · Attention e Transformer](README.md#settimana-06)

- [ ] **Esegui** · Confronta la tua attention con un riferimento PyTorch usando tensori piccoli, stesso dtype e dropout disattivato. Cambia solo i token in coda.
- [ ] **Verifica** · Output coerenti entro la tolleranza dichiarata. Gli output alle posizioni precedenti rimangono invariati e i pesi mascherati sono nulli entro tolleranza.
- [ ] **Salva** · Test di parità e di causalità con le forme di Q, K, V.

<a name="test-07"></a>

## Test 07 · Memoria KV

[Argomenti e fonti · Architetture moderne](README.md#settimana-07)

- [ ] **Esegui** · Deriva la memoria KV per MHA, GQA e MLA. Usa specifiche documentate e indica cosa il runtime conserva davvero o cosa stai assumendo.
- [ ] **Verifica** · Una configurazione MHA o GQA piccola coincide con il numero di byte dei tensori creati. Per tutte e tre le architetture riporta unità, dtype, token, batch e assunzioni.
- [ ] **Salva** · Calcolatore o foglio di calcolo e tabella con riferimenti.

<a name="test-08"></a>

## Test 08 · Generazione con cache

[Argomenti e fonti · Generazione autoregressiva](README.md#settimana-08)

- [ ] **Esegui** · Su un mini GPT, confronta il decoding con e senza cache in eval mode su prefissi di due lunghezze. Misura anche la perplexity su uno split fisso.
- [ ] **Verifica** · I logits coincidono entro tolleranza e il decoding greedy produce gli stessi token su esempi senza quasi-parità. La perplexity si riproduce sulla stessa configurazione.
- [ ] **Salva** · Test di parità, configurazione e report del mini GPT.
