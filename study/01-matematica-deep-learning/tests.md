# Test di verifica · Capitolo 01

[Capitolo](README.md) · [Registro](../progress.md) · [Domande da colloquio](interview.md)

Spunta i passaggi dopo aver eseguito la prova. Nel registro collega l’output, la configurazione e gli eventuali casi falliti. Quando un limite hardware blocca una misura, annotalo con lo stato effettivo.

<a name="test-01"></a>

## Test 01 · Gradienti numerici (CPU)

[Lezione](lezioni/01-fondamenti-matematici.md) · [Esercizi 1A–1D](esercizi.md#settimana-01) · [Autotest Python](laboratorio-01/README.md)

- [ ] **Esegui** · Calcola a mano un prodotto 2×3 per 3×1. In NumPy float64, confronta i gradienti analitici di MSE e cross-entropy sui logits con differenze finite centrate su un batch sintetico.
- [ ] **Verifica** · Il prodotto coincide con il calcolo a mano. Per i gradienti usa h = 1e-5 e verifica np.allclose con rtol=1e-4 e atol=1e-6. Controlla che loss e gradienti restino finiti con logits grandi.
- [ ] **Salva** · Esempio svolto, script riproducibile e massimo errore assoluto.

<a name="test-02"></a>

## Test 02 · MLP e backpropagation

[Lezione](lezioni/02-mlp-backpropagation.md) · [Esercizi 2A–2D](esercizi.md#settimana-02)

- [ ] **Esegui** · Costruisci la stessa rete a due strati in NumPy e PyTorch. Copia pesi e bias, usa float64 e un batch fisso lontano dai punti non differenziabili di ReLU.
- [ ] **Verifica** · Confronta output e gradienti di entrambi gli strati con rtol=1e-5 e atol=1e-7. Verifica che il codice segnali un batch di dimensioni incompatibili.
- [ ] **Salva** · Test ripetibile dei gradienti e tabella delle forme dei tensori.

<a name="test-03"></a>

## Test 03 · Confronto fra optimizer

[Lezione](lezioni/03-training-ottimizzazione.md) · [Esercizi 3A–3D](esercizi.md#settimana-03)

- [ ] **Esegui** · Confronta SGD, momentum e AdamW usando gli stessi split, modello, budget e almeno tre seed condivisi. Documenta gli hyperparameter.
- [ ] **Verifica** · Ogni run produce curve train e validation con loss finite. Riporta media e variabilità della metrica di validation e discuti un segnale di overfitting se osservato.
- [ ] **Salva** · Configurazioni, curve e riepilogo per seed.

<a name="test-04"></a>

## Test 04 · CNN e RNN

[Lezione](lezioni/04-cnn-rnn-sequenze.md) · [Esercizi 4A–4D](esercizi.md#settimana-04)

- [ ] **Esegui** · Costruisci una CNN e una RNN minima con input sintetici. Calcola a mano forme e numero di parametri e verifica il comportamento della RNN su sequenze di due lunghezze.
- [ ] **Verifica** · Forme e conteggi coincidono con l'implementazione. Per la RNN misura tempo e norma dei gradienti a protocollo fisso e descrivi i limiti del confronto.
- [ ] **Salva** · Test sulle forme, conteggio dei parametri e confronto breve.
