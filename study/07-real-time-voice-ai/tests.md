# Test di verifica · Capitolo 07

[Capitolo](README.md) · [Registro](../progress.md) · [Domande da colloquio](interview.md)

Spunta i passaggi dopo aver eseguito la prova. Nel registro collega l’output, la configurazione e gli eventuali casi falliti. Quando un limite hardware blocca una misura, annotalo con lo stato effettivo.

<a name="test-22"></a>

## Test 22 · Valutazione ASR

[Argomenti e fonti · Speech models](README.md#settimana-22)

- [ ] **Esegui** · Usa audio pubblico con trascrizioni e confronta due configurazioni sullo stesso insieme, fissando normalizzazione del testo e modalità di misurazione.
- [ ] **Verifica** · Verifica a mano WER o CER su un esempio. Il report contiene WER, RTF, durata audio e configurazione, con almeno un caso di errore analizzato.
- [ ] **Salva** · Riferimenti al dataset, configurazioni e metriche per clip.

<a name="test-23"></a>

## Test 23 · Latenza vocale e interruzioni

[Argomenti e fonti · Real-time architecture](README.md#settimana-23)

- [ ] **Esegui** · Registra timestamp di fine turno, ASR finale, primo token, primo audio riprodotto e cancellazione. Ripeti casi normali e con barge-in.
- [ ] **Verifica** · Definisci il punto di partenza della TTFA e riporta p50, p95 e numerosità. Con un test ripetibile, verifica che l'audio del turno annullato non riprenda.
- [ ] **Salva** · Timeline di esempio, misure grezze e test di interruzione.
