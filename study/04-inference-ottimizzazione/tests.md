# Test di verifica · Capitolo 04

[Capitolo](README.md) · [Registro](../progress.md) · [Domande da colloquio](interview.md)

Spunta i passaggi dopo aver eseguito la prova. Nel registro collega l’output, la configurazione e gli eventuali casi falliti. Quando un limite hardware blocca una misura, annotalo con lo stato effettivo.

<a name="test-12"></a>

## Test 12 · Roofline e matmul

[Argomenti e fonti · Computer architecture](README.md#settimana-12)

- [ ] **Esegui** · Stima FLOP, byte e intensità aritmetica per due forme di matrice. Misura lo stesso operatore con warm-up e sincronizzazione se usi GPU.
- [ ] **Verifica** · Riporta ipotesi sul traffico, unità e mediana di più run. Spiega se i dati sostengono l'ipotesi compute-bound o memory-bound e quali misure mancano.
- [ ] **Salva** · Calcolo, tempi grezzi e nota sui colli di bottiglia.

<a name="test-13"></a>

## Test 13 · Prefill, decode e concorrenza

[Argomenti e fonti · Inference internals](README.md#settimana-13)

- [ ] **Esegui** · Misura un modello fisso per almeno due lunghezze di prompt e due livelli di concorrenza, con output e warm-up controllati.
- [ ] **Verifica** · Ogni cella riporta TTFT, TPOT per richieste con almeno due token generati, throughput e numerosità. Separa errori e timeout dalle richieste riuscite.
- [ ] **Salva** · Matrice delle run e log con timestamp e configurazione.

<a name="test-14"></a>

## Test 14 · Qualità della quantizzazione

[Argomenti e fonti · Quantizzazione](README.md#settimana-14)

- [ ] **Esegui** · Confronta almeno due precisioni dello stesso modello, con la stessa suite di prompt, metrica di qualità, hardware e decoding.
- [ ] **Verifica** · Riporta precisione reale del backend, memoria di picco, latenza e metrica di qualità. Documenta eventuali variabili che non sei riuscito a controllare.
- [ ] **Salva** · Configurazione, risultati grezzi e almeno un errore qualitativo osservato o un limite del set.

<a name="test-15"></a>

## Test 15 · Confronto fra runtime

[Argomenti e fonti · Inference engines](README.md#settimana-15)

- [ ] **Esegui** · Scegli due backend compatibili con il tuo hardware. Mantieni fissi modello, precisione, prompt e token generati per quanto supportato.
- [ ] **Verifica** · Entrambi i runtime passano uno smoke test. Le differenze di template, backend o formato del modello sono registrate e considerate nell'interpretazione.
- [ ] **Salva** · Comandi, manifest dell'ambiente e tabella comparativa.

<a name="test-16"></a>

## Test 16 · Correttezza e profiling di un kernel

[Argomenti e fonti · GPU programming e profiling](README.md#settimana-16)

- [ ] **Esegui** · Confronta un kernel elementwise o matmul con PyTorch su almeno tre forme, inclusa una dimensione non multipla del tile.
- [ ] **Verifica** · Output entro una tolleranza motivata dal dtype per tutte le forme. Se disponibile una GPU compatibile, salva una traccia con kernel e trasferimenti identificabili.
- [ ] **Salva** · Test di parità e trace, oppure motivazione del profiling rimandato.
