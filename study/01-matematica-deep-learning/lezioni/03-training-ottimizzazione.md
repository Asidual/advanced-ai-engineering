# Settimana 03 · Training e ottimizzazione

[Capitolo](../README.md) · [Test 03](../tests.md#test-03) · [Scheda di esercizi](../esercizi.md#settimana-03)

## Video da guardare

- **Base · Inizializzazione e BatchNorm** · Segui gli esempi sulla distribuzione delle attivazioni lungo i layer. Prima di **3D**, scrivi quale misura useresti per confrontare due inizializzazioni. [Stanford CS231n, Training Neural Networks I (EN)](https://www.youtube.com/watch?v=wEoyxE0GP2M)
- **Approfondimento · Update rules** · Concentrati sulla parte iniziale dedicata alle regole di aggiornamento. Annota quale stato mantiene ciascun optimizer, quindi svolgi **3A** e usa **3C** per confrontarne gli effetti. Per il passaggio da Adam ad AdamW usa la sezione 5 della lezione. [Stanford CS231n, Training Neural Networks II (EN)](https://www.youtube.com/watch?v=_JB0AO7QxSA)

## Conoscenze di base

### 1. Anatomia di un passo di training

Il dataloader produce input e target. In training mode, il modello produce logits o predizioni. La loss combina gli errori secondo la riduzione dichiarata. Il backward accumula gradienti nei parametri. L’optimizer li legge, aggiorna i parametri e modifica il proprio stato. Il prossimo step parte con gradienti azzerati, salvo accumulo intenzionale. La validation misura la generalizzazione durante lo sviluppo. Il test set resta riservato alla valutazione finale.

Primi controlli quando il training fallisce. Verifica input e target, analizza un batch a mano, misura la loss al primo step e assicurati che i pesi cambino. Prova a far apprendere un solo batch pulito con abbastanza capacità e senza regolarizzazione aggressiva. Se il modello non riesce, controlla il data flow prima di spendere tempo nella ricerca degli hyperparameter. [Deep Learning, cap. 8 e 11](https://www.deeplearningbook.org/)

### 2. SGD, momentum e Adam

Con gradiente del minibatch `gₜ`, SGD puro aggiorna `θₜ₊₁ = θₜ−ηₜgₜ`. Il minibatch contiene una stima del gradiente della loss empirica. Lo shuffle, la dimensione del batch e il learning rate influenzano rumore e stabilità. Con un gradiente scalare di `−3` e learning rate `0,1`, un parametro aumenta di `0,3`.

Una convenzione per momentum è `vₜ=μvₜ₋₁+gₜ` e `θₜ₊₁=θₜ−ηₜvₜ`. Accumula direzioni coerenti nel tempo, mentre cambi di segno ripetuti tendono a compensarsi. Controlla la convenzione del framework prima di aspettarti la stessa traiettoria a partire dallo stesso `μ`.

Adam mantiene una media esponenziale del gradiente e del suo quadrato, `mₜ=β₁mₜ₋₁+(1−β₁)gₜ` e `vₜ=β₂vₜ₋₁+(1−β₂)gₜ²`. Con stato iniziale a zero applica le correzioni `m̂ₜ=mₜ/(1−β₁ᵗ)` e `v̂ₜ=vₜ/(1−β₂ᵗ)`, poi usa un aggiornamento per coordinata proporzionale a `m̂ₜ/(√v̂ₜ+ε)`. Il vantaggio della riscalatura va valutato con qualità, stabilità e memoria del suo stato. [Dive into Deep Learning, Optimization Algorithms](https://d2l.ai/chapter_optimization/index.html)

### 3. Scheduler, warmup e confronto con una baseline

Il learning rate può diminuire dopo soglie, seguire una curva cosine o adattarsi a una metrica che smette di migliorare. Il warmup parte con un learning rate più basso e lo aumenta nei primi update per controllare i transitori iniziali. Inizia con una baseline semplice e cambia una variabile alla volta. Registra se lo scheduler avanza a ogni step, a ogni epoch o in risposta alla validation. Con gradient accumulation, distingui minibatch e optimizer update.

### 4. Generalizzazione, dropout e weight decay

Una loss train che migliora mentre la validation peggiora è un segnale di overfitting. Una loss alta su entrambe indica che hai ancora da distinguere capacità, ottimizzazione e qualità dei dati. Registra split, trasformazioni, seed e criterio di scelta del checkpoint. Adatta il modello alla validation e misura sul test set una volta fissate le decisioni.

Con inverted dropout e probabilità `p` di azzeramento, gli elementi trattenuti in training vengono moltiplicati per `1/(1−p)`. In eval l’operazione è identità. Il weight decay tende a contrarre i pesi durante gli aggiornamenti. L’early stopping seleziona un checkpoint sulla validation. I tre interventi agiscono in punti diversi e il loro effetto si misura con esperimenti controllati. [Deep Learning, cap. 7](https://www.deeplearningbook.org/)

## Conoscenze avanzate

### 5. Perché AdamW e penalità L2 divergono

Aggiungere `(λ/2)‖θ‖²` alla loss inserisce `λθ` nel gradiente. Con SGD puro, lo step si riscrive come `(1−ηλ)θ−ηg`. Con Adam quel termine passa dentro momenti e riscalatura per coordinata. AdamW applica separatamente la contrazione e l’aggiornamento basato sul gradiente della loss. Due optimizer con lo stesso valore numerico dichiarato di `weight_decay` possono quindi produrre una dinamica diversa. Documenta anche quali gruppi di parametri ricevono decay. [Loshchilov e Hutter, Decoupled Weight Decay Regularization](https://arxiv.org/abs/1711.05101) · [PyTorch AdamW](https://docs.pytorch.org/docs/main/generated/torch.optim.AdamW.html)

### 6. Inizializzazione e propagazione dei gradienti

In profondità il backward moltiplica ripetutamente Jacobiani. Direzioni amplificate a ogni layer possono esplodere. Quelle contratte tendono a sparire. Anche il forward soffre se la scala delle attivazioni collassa o cresce di layer in layer. Saturazione di sigmoid o tanh, pesi mal calibrati e assenza di percorsi residuali sono elementi da controllare.

Nell’analisi semplificata di un layer denso con pesi indipendenti e centrati, la varianza della combinazione lineare cresce approssimativamente come `fan_in · Var(w) · Var(x)`. Xavier bilancia forward e backward con varianza target `2/(fan_in+fan_out)`. He per ReLU usa tipicamente `2/fan_in`, perché la rettifica riduce il secondo momento degli input simmetrici. Sono ipotesi d’inizializzazione. Verifica empiricamente attivazioni, gradienti e frazione di unità inattive per layer. [Glorot e Bengio](https://proceedings.mlr.press/v9/glorot10a.html) · [He e altri](https://arxiv.org/abs/1502.01852)

### 7. BatchNorm, LayerNorm e RMSNorm

| Metodo | Statistiche | Aspetto da verificare |
| --- | --- | --- |
| BatchNorm | Media e varianza per canale, sugli assi di batch e, nelle forme convoluzionali usuali, anche spaziali | Durante l’inferenza usa normalmente statistiche mobili. Batch piccoli e shift di distribuzione possono rendere il comportamento più sensibile. |
| LayerNorm | Media e varianza sulle feature o sugli assi finali specificati, per esempio per token | Il risultato di un token con normalizzazione sulle feature non dipende dagli altri esempi del batch. |
| RMSNorm | Secondo momento non centrato sulle feature | Divide per `√(mean(x²)+ε)` e applica in genere una scala appresa. Non sottrae la media. |

BatchNorm e LayerNorm applicano tipicamente una normalizzazione `(x−μ)/√(σ²+ε)` seguita da scala e bias opzionali. Per distinguere gli assi, cambia gli altri esempi del batch tenendo fisso un esempio di riferimento. Esegui lo stesso esperimento in training mode e in eval. [Batch Normalization](https://arxiv.org/abs/1502.03167) · [Layer Normalization](https://arxiv.org/abs/1607.06450) · [RMSNorm](https://arxiv.org/abs/1910.07467)

### 8. Clipping, precisione mista e debugging

Il clipping globale moltiplica tutti i gradienti per lo stesso fattore `min(1, τ/‖g‖)` quando la norma supera la soglia `τ`. Registra la norma prima del clipping e quante volte interviene. Se il clipping è quasi costante, controlla scala della loss e learning rate. Il clipping per valore modifica invece ogni componente separatamente e può cambiare la direzione.

Con automatic mixed precision (AMP), autocast sceglie il dtype in base all’operazione. Con float16, il loss scaling moltiplica la loss prima del backward per aiutare a rappresentare gradienti piccoli. Il gradient scaler riporta i gradienti alla scala originale prima del passo. Se vuoi misurarli o fare clipping, chiamalo per l’unscale prima di intervenire. BF16 ha più range dinamico di FP16 ma meno precisione nella mantissa. Disponibilità e prestazioni dipendono da dispositivo e operazioni. Parti da un riferimento FP32, confronta loss e metriche e controlla i gradienti non finiti. [PyTorch, ricetta AMP](https://docs.pytorch.org/tutorials/recipes/recipes/amp_recipe.html)

### Prossimo passo

Registra i risultati per seed e giustifica il budget di tuning. Decidi prima se vuoi confrontare configurazioni iniziali uguali oppure optimizer configurati con lo stesso budget di ricerca. [Esercizi 3A–3D](../esercizi.md#settimana-03)
