# Test di verifica · Capitolo 03

[Capitolo](README.md) · [Registro](../progress.md) · [Domande da colloquio](interview.md)

Spunta i passaggi dopo aver eseguito la prova. Nel registro collega l’output, la configurazione e gli eventuali casi falliti. Quando un limite hardware blocca una misura, annotalo con lo stato effettivo.

<a name="test-09"></a>

## Test 09 · Split e checkpoint

[Argomenti e fonti · Pre-training](README.md#settimana-09)

- [ ] **Esegui** · Controlla la disgiunzione degli split con identificativi o hash dopo la deduplicazione. Su un modello piccolo confronta una run continua e una interrotta a metà, ripresa dal checkpoint.
- [ ] **Verifica** · Nessun duplicato esatto tra split. Con configurazione deterministica verifica step, stato dell'optimizer e loss dopo il resume, con tolleranza esplicitata.
- [ ] **Salva** · Report sulla separazione degli split e log del resume.

<a name="test-10"></a>

## Test 10 · Baseline e LoRA

[Argomenti e fonti · Fine-tuning e PEFT](README.md#settimana-10)

- [ ] **Esegui** · Confronta modello base e adapter su uno split held-out con gli stessi prompt, metrica e configurazione di generazione. Verifica i parametri trainable.
- [ ] **Verifica** · I pesi base previsti restano congelati. I due modelli sono valutati sullo stesso set e riporti qualità, tempo, memoria disponibile e almeno due errori rappresentativi.
- [ ] **Salva** · Dataset card, configurazione e report baseline/adapter.

<a name="test-11"></a>

## Test 11 · Preference data e DPO

[Argomenti e fonti · Alignment e RL](README.md#settimana-11)

- [ ] **Esegui** · Prepara un piccolo dataset con prompt, risposta preferita e scartata. Controlla coppie identiche, campi mancanti e duplicati tra split prima di una breve run.
- [ ] **Verifica** · Il validatore scarta gli esempi difettosi. Confronta la preferenza del modello pre e post training sullo stesso held-out, annotando numerosità e bias possibili.
- [ ] **Salva** · Validatore, dati di esempio e confronto prima/dopo.
