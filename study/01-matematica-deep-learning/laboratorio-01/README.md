# Laboratorio 01 · Autotest in Python

[Lezione](../lezioni/01-fondamenti-matematici.md) · [Esercizi 1A–1D](../esercizi.md#settimana-01) · [Test 01](../tests.md#test-01)

Gli 11 test usano la libreria standard di Python e girano su CPU. Completa le quattro funzioni in [implementazione.py](implementazione.py). Il file di partenza contiene le firme, il contratto degli input e un `NotImplementedError` per ogni funzione. Il primo giro serve a vedere quali verifiche copre la suite.

Dalla radice del repository esegui

```powershell
python -m unittest discover -s study/01-matematica-deep-learning/laboratorio-01 -v
```

1. Implementa `matvec` e `matmul` dopo i calcoli a mano. Verifica prodotti rettangolari, dimensioni incompatibili e righe irregolari.
2. Implementa `mse` con la riduzione per media e verifica valore e gradiente.
3. Implementa `cross_entropy` con logit shift per riga, perdita media e gradiente. Controlla stabilità con logits grandi, invarianza allo shift e label fuori intervallo.
4. Esegui tutti i test e confronta i gradienti con differenze finite. Completa anche [le prove NumPy previste dal capitolo](../tests.md#test-01) e registra h, errore massimo e interpretazione.

I test verificano il contratto su piccoli esempi deterministici. Per l’esercizio scritto motiva la derivazione, la riduzione scelta e come gestiresti input reali di dimensioni maggiori.
