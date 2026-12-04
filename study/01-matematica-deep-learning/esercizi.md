# Esercizi e autovalutazione · Capitolo 01

[Capitolo](README.md) · [Test settimanali](tests.md) · [Registro](../progress.md)

Svolgi prima gli esercizi di base con carta e penna. Poi passa al codice e ai casi avanzati. Per ogni prova registra ipotesi, calcoli, output osservato e una frase su cosa potrebbe farla fallire. Riporta l’esito effettivo nel registro. Quando sei pronto per una correzione, porta i tuoi passaggi e l’eventuale errore.

| Settimana | Base | Avanzata | Prova di passaggio |
| --- | --- | --- | --- |
| [01](#settimana-01) | 1A–1B | 1C–1D | [Test 01](tests.md#test-01) |
| [02](#settimana-02) | 2A–2B | 2C–2D | [Test 02](tests.md#test-02) |
| [03](#settimana-03) | 3A–3B | 3C–3D | [Test 03](tests.md#test-03) |
| [04](#settimana-04) | 4A–4B | 4C–4D | [Test 04](tests.md#test-04) |

<a name="settimana-01"></a>

## Settimana 01 · Matematica

[Lezione](lezioni/01-fondamenti-matematici.md) · [Autotest Python](laboratorio-01/README.md)

### 1A · Base · Forme, prodotti e broadcasting

- Usa `A=[[2,−1,3],[0,4,−2]]` e `x=[1,2,−1]`. Calcola `Ax` mostrando i prodotti scalari. Calcola poi `AB` con `B=[[1,0],[2,1],[−1,3]]`. Scrivi la forma prima di fare i conti.
- Per `X(5,3)` e `W(2,3)`, stabilisci la forma di `Z=XWᵀ`. Confronta un bias `b(2,)` con un offset per esempio `c(5,)`. Specifica come cambieresti la forma di `c` per usarlo correttamente.
- Verifica i prodotti con Python. Completa la prova quando il calcolo manuale e l’output coincidono e sai giustificare ogni dimensione.

### 1B · Base · Gradienti, Bayes e MLE

- Per `ŷ=[1,−2,4]` e `y=[0,1,2]`, calcola loss e gradiente MSE rispetto a tutte le predizioni. Ripeti con riduzione per somma e indica cosa cambia.
- Siano `P(A)=0,3`, `P(B|A)=0,8` e `P(B|¬A)=0,2`. Calcola `P(B)` e `P(A|B)`. Scrivi la decomposizione di probabilità totale.
- In una sequenza Bernoulli con 7 successi su 20 prove, scrivi log-likelihood e MLE. Tratta anche il caso con zero successi e motiva dove cade il massimo.

### 1C · Avanzata · Jacobiano, Hessiana e SVD

- Per `f(x,y)=(xy,x²+y)` calcola il Jacobiano in `(2,−1)` e usa `v=(1,3)` per ottenere la derivata direzionale. Controlla la stessa direzione con differenze finite.
- Per `L(w)=mean((Xw−y)²)` con `X=[[1,2],[0,1],[2,−1]]` e `y=[1,0,−1]`, calcola gradiente e Hessiana. Verifica simmetria e confronta almeno una colonna della Hessiana con differenze finite del gradiente.
- Su `M=[[3,0],[0,1],[0,0]]`, calcola `MᵀM`, rango ed errore di un’approssimazione di rango 1. Confronta errore teorico e norma di Frobenius del residuo.

### 1D · Avanzata · Cross-entropy stabile e controllo dei gradienti

- Usa logits `[[3,0,−2],[−1,4,0]]` e label `[0,2]`. Deriva la loss media e il gradiente. Ripeti dopo aver aggiunto 1000 a tutti i logits di una sola riga.
- Confronta con differenze finite per tre valori di `h`, per esempio `1e-3`, `1e-5` e `1e-7`. Registra errore massimo e comportamento in prossimità di gradienti molto piccoli.
- Per `p=(0,75;0,25)` e `q=(0,5;0,5)`, calcola entropia di `p`, cross-entropy, KL in entrambe le direzioni e verifica la relazione fra le prime tre quantità.

<a name="settimana-02"></a>

## Settimana 02 · MLP e backpropagation

[Lezione](lezioni/02-mlp-backpropagation.md)

### 2A · Base · Forward a mano

- Usa `X=[[1,2],[−1,1]]` con tre neuroni nascosti, `W₁=[[1,0],[0,1],[1,−1]]`, `b₁=[0,−1,1]`, `W₂=[[1,2,−1],[0,−1,1]]` e `b₂=[1,0]`. Calcola `Z₁`, `A₁` con ReLU e `Z₂`, indicando la forma di ogni passaggio.
- Con label `[0,1]` calcola la cross-entropy media. Cambia l’attivazione in SiLU e descrivi quali valori intermedi cambiano.

### 2B · Base · Chain rule e confronto di attivazioni

- Per `L=(x²+2x−1)²` disegna il grafo e calcola `dL/dx` in `x=2`. Evidenzia i due contributi che attraversano `x²` e `2x`.
- Disegna ReLU, GELU, SiLU e le rispettive derivate a mano o con Python. Confronta un input negativo, zero e un input positivo. Annota come il framework tratta ReLU in zero.

### 2C · Avanzata · Backward vettoriale

- Implementa un MLP NumPy con `B=4, D=3, H=5, C=2` e seed fisso. Verifica di essere lontano dai punti angolosi di ReLU, oppure usa un’attivazione liscia. Deriva e implementa i gradienti di pesi e bias.
- Confronta tutti gli intermedi e gradienti con PyTorch su CPU e float64. Ripeti dopo aver cambiato la taglia del batch. Registra il maggiore errore per tensore.

### 2D · Avanzata · Individuare tre bug

- In tre run separate, introduci intenzionalmente una seconda divisione per il batch, una somma del bias sull’asse sbagliato e un punto di ReLU vicino a zero nel gradient check.
- Per ogni caso salva il test fallito, l’ipotesi e la prova che la correzione risolve proprio quella discrepanza. Spiega in inglese perché il transpose del gradiente conta nel backward.

<a name="settimana-03"></a>

## Settimana 03 · Training e ottimizzazione

[Lezione](lezioni/03-training-ottimizzazione.md)

### 3A · Base · Aggiornamenti scalari

- Parti da `θ=2`, `η=0,1`, due gradienti `g₁=3` e `g₂=−1`. Calcola i due update di SGD puro e SGD con momentum `μ=0,9` e velocità iniziale zero. Allinea le convenzioni prima di confrontare con il framework.
- Calcola il primo update di AdamW scegliendo e dichiarando `β₁`, `β₂`, `ε` e `λ`. Separa la parte di gradiente dalla parte di decadimento e indica quando cambia lo stato interno.

### 3B · Base · Training loop e controllo di un batch

- Usa un piccolo dataset sintetico con seed fisso e fai apprendere un batch a un MLP. Registra loss, una norma del gradiente e differenza dei pesi dopo il primo step.
- Inserisci validation separata. Controlla che la validation non modifichi i parametri. Esegui lo stesso input più volte in train ed eval con dropout attivo e spiega il comportamento.

### 3C · Avanzata · Benchmark degli optimizer

- Con lo stesso split e tre seed, confronta SGD, momentum e AdamW con budget dichiarato. Salva curve, tempo, configurazione e metrica di validation.
- Se studi il warmup, cambia solo lo scheduler per una seconda coppia di prove. Allinea il numero di update e annota se il confronto misura stabilità iniziale o qualità finale. Spiega cosa sarebbe necessario per attribuire una differenza all’optimizer.

### 3D · Avanzata · Stabilità e normalizzazione

- Confronta Xavier e He in un MLP più profondo, a parità di funzione di attivazione, misurando deviazione standard delle attivazioni e norma dei gradienti per layer.
- Cambia gli altri esempi di un batch lasciandone uno invariato. Confronta BatchNorm, LayerNorm e RMSNorm e indica quali statistiche cambiano.
- Prova a indurre clipping con una soglia piccola e registra la norma prima e dopo. Se hai un ambiente AMP compatibile, ripeti con confronto FP32 e verifica l’ordine unscale–clipping–step.

<a name="settimana-04"></a>

## Settimana 04 · CNN, RNN e sequenze

[Lezione](lezioni/04-cnn-rnn-sequenze.md)

### 4A · Base · Forma e parametri di una CNN

- Per input `(B,2,9,7)` usa una prima convoluzione con tre canali in output, kernel `3×3`, stride 2, padding 1 e bias. Aggiungi un secondo layer con quattro canali, kernel `3×3`, stride 1, padding 0 e bias.
- Calcola le forme dopo ogni layer, il numero di parametri e il receptive field teorico lungo un asse. Verifica con l’implementazione e individua un caso in cui il padding cambia l’output su un bordo.

### 4B · Base · Una RNN a mano

- Usa `h₀=0`, `w_x=0,5`, `w_h=0,8` e `b=0,1` con attivazione tanh. Per `x=[1,0,−1]` calcola `h₁`, `h₂` e `h₃`. Ripeti invertendo l’ordine degli input. Confronta stato finale e parametri.
- Estendi a un batch con lunghezze 2 e 3. Indica quale stato usare per ciascun esempio e come controlleresti che il padding non entri nella loss.

### 4C · Avanzata · BPTT, gating e diagnosi

- Su una RNN piccola misura `‖∂L/∂hₜ‖` per diversi passi con loss sull’ultimo step e due lunghezze. Ripeti cambiando una sola proprietà del peso ricorrente o la cella.
- Confronta con truncated BPTT usando una finestra esplicita. Annota dove il flusso di gradiente si interrompe e quale informazione può comunque passare nello stato.
- Progetta un piccolo problema di richiamo del primo token. Confronta RNN e GRU o LSTM a parità di dati e budget dichiarato. Esplicita se hai reso uguale hidden size o numero di parametri.

### 4D · Avanzata · Attention e generazione

- Usa tre value scalari `[2,−1,50]` e score `[1,2,3]`. Maschera il terzo token, calcola i pesi e il contesto, poi cambia solo il value mascherato e verifica l’invarianza.
- Disegna il flusso encoder–decoder con teacher forcing e il flusso di inferenza. Indica come un errore al primo token può influenzare il resto della generazione.

## Consegna finale del capitolo

Prepara il [progetto Neural Network From Scratch](../../projects/neural-network-from-scratch/README.md) con forward e backward NumPy, parità con PyTorch, gradient check, curve per almeno tre seed e un README riproducibile. Documenta una scelta contestabile, per esempio una funzione di attivazione o un optimizer, e una prova che potrebbe farti cambiare scelta. Chiudi con una risposta orale in inglese dal [set di domande del capitolo](interview.md).
