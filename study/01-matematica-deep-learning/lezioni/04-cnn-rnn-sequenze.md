# Settimana 04 · CNN, RNN e sequenze

[Capitolo](../README.md) · [Test 04](../tests.md#test-04) · [Scheda di esercizi](../esercizi.md#settimana-04)

## Video da guardare

- **Base · CNN** · Segui il movimento del filtro e il pooling. Metti in pausa quando cambiano stride o padding e prevedi la forma risultante prima di passare a **4A**. [MIT 6.S191, Convolutional Neural Networks (EN)](https://www.youtube.com/watch?v=pqIcoskUuWs)
- **Approfondimento · RNN, LSTM e attention** · Parti dal passaggio sullo stato ricorrente, poi osserva come i gate modificano il flusso di informazione. Riprendi **4B–4D** per misurare i gradienti e ragionare sulla maschera di attention. [MIT 6.S191, Recurrent Neural Networks, Transformers, and Attention (EN)](https://www.youtube.com/watch?v=GvezxUdLrEk)

## Conoscenze di base

### 1. CNN, kernel e dimensioni

Una CNN applica un piccolo filtro a regioni locali riusando gli stessi pesi in posizioni diverse. Nei framework deep learning lo strato chiamato convoluzione implementa in genere la correlazione incrociata, senza invertire il kernel. Lo **stride** è il passo fra finestre. Il **padding** aggiunge valori ai bordi e modifica la forma di output. La **dilation** distanzia i punti del filtro.

Per lunghezza `L`, kernel `K`, padding simmetrico `P`, stride `S` e dilation `D`, la lunghezza di output è `⌊(L+2P−D(K−1)−1)/S+1⌋`. La formula si applica separatamente ad altezza e larghezza. Un kernel 3×3 con stride 2 e padding 1 trasforma una mappa 7×7 in 4×4. Con `groups=1` e bias, i parametri sono `C_out(C_in K_h K_w+1)`. Il numero di pesi è indipendente dalla dimensione spaziale. Il calcolo cresce con il numero di posizioni di output. [Dive into Deep Learning, Convolutional Neural Networks](https://d2l.ai/chapter_convolutional-neural-networks/index.html)

### 2. Receptive field, pooling e limiti

Il receptive field è la regione dell’input che può contribuire teoricamente a una posizione di output. Due layer con kernel 3 e stride 1 danno un campo teorico di ampiezza 5 lungo un asse. Max pooling seleziona un massimo locale. Average pooling aggrega una media locale. Entrambi possono ridurre il costo dei layer successivi, perdendo dettaglio spaziale. Il peso realmente attribuito alle posizioni può concentrarsi su una parte del campo teorico.

Con limiti di bordo o stride, una traslazione dell’input può cambiare l’allineamento delle finestre. Distingui **equivarianza**, in cui la feature si sposta, e **invarianza**, in cui l’output osservato resta uguale. Global average pooling aggrega le posizioni ma un modello completo può ancora essere sensibile alle condizioni di bordo.

### 3. RNN, hidden state e sequence output

Per un’implementazione con colonna singola, `hₜ=tanh(W_x xₜ+W_h hₜ₋₁+b)`. Il modello applica gli stessi pesi a ogni step. Con input di dimensione `D` e hidden di dimensione `H`, la cella con un solo bias ha `HD+H²+H` parametri. Il numero di passi influenza calcolo e attivazioni da conservare. Le API che usano due bias separati contano un ulteriore vettore di dimensione `H`.

Nella convenzione batch-first, `X(B,T,D)` produce in genere una sequenza `(B,T,H)` e uno stato finale per sequenza. Usa l’ultimo stato valido per classificare una sequenza, oppure un output per passo se il task richiede tagging. Con padding, mantieni le lunghezze e maschera loss o aggregazioni. Verifica che aggiungere padding non sposti la valutazione dichiarata. [Dive into Deep Learning, Recurrent Neural Networks](https://d2l.ai/chapter_recurrent-neural-networks/index.html)

## Conoscenze avanzate

### 4. Propagare il receptive field tra layer

Mantieni ampiezza `R` e distanza `J`, nell’input originale, tra posizioni adiacenti del layer corrente. Parti da `R₀=1` e `J₀=1`. Per il layer successivo usa `Rₗ=Rₗ₋₁+(Kₗ−1)DₗJₗ₋₁` e `Jₗ=Jₗ₋₁Sₗ`. Per due layer 3×3 con stride rispettivamente 2 e 1, il campo teorico lungo un asse è `3+2·2=7`. Un test con un impulso e pesi non nulli aiuta a verificare dipendenze spaziali e condizioni di bordo.

### 5. Backpropagation Through Time (BPTT)

Srotola la RNN nel tempo e applica backpropagation al grafo risultante. I pesi ricorrenti sono condivisi, quindi la derivata di ciascun peso accumula contributi da tutti i passi. Per propagare da `hₜ` a `hₛ` con `s<t`, componi i Jacobiani lungo la catena. Per una tanh, `∂hₜ/∂hₜ₋₁ = diag(1−hₜ²)W_h`. I prodotti possono attenuare o amplificare gradienti, a seconda di pesi, attivazioni e direzione. Misurare solo la norma finale può nascondere la perdita di segnale presso i primi passi.

Truncated BPTT spezza l’orizzonte attraverso cui scorrono i gradienti. Può riusare lo stato numerico fra segmenti con il grafo staccato. Questo riduce la memoria, ma impedisce a una loss di inviare credito attraverso il confine del segmento. Studia l’effetto con due lunghezze e loss sull’ultimo step, mantenendo batch, pesi e distribuzione dei dati confrontabili. [Deep Learning, cap. 10](https://www.deeplearningbook.org/)

### 6. LSTM e GRU

LSTM aggiunge uno stato di cella `cₜ` e gate input `iₜ`, forget `fₜ` e output `oₜ`. I gate sono di solito sigmoidi applicate a trasformazioni di `[xₜ,hₜ₋₁]`. La candidata `gₜ` usa in genere tanh. Gli aggiornamenti sono `cₜ=fₜ⊙cₜ₋₁+iₜ⊙gₜ` e `hₜ=oₜ⊙tanh(cₜ)`. Il cammino additivo nella cella facilita il trasporto dell’informazione quando il forget gate è vicino a 1. I gate modulano il percorso e vanno comunque misurati sui dati.

GRU combina memoria e hidden state e usa in genere reset e update gate. Nella convenzione in cui `zₜ` è la quota di stato precedente, `hₜ=zₜ⊙hₜ₋₁+(1−zₜ)⊙h̃ₜ`. Il reset gate controlla quanto stato precedente entra nella candidata. Esistono convenzioni inverse per `zₜ` e varianti nell’ordine delle operazioni. Controlla l’implementazione prima di confrontare pesi e conteggi. A parità di `H`, una GRU standard usa tre trasformazioni contro le quattro di LSTM, contate come gruppi di gate e candidata. [Dive into Deep Learning, Gated Recurrent Networks](https://d2l.ai/chapter_recurrent-modern/lstm.html)

### 7. Encoder–decoder, seq2seq e attention

L’encoder trasforma la sequenza sorgente in stati. Il decoder genera la sequenza target usando un contesto. Un contesto fisso può diventare un collo di bottiglia per sequenze lunghe. Con attention, a ogni passo il decoder forma una query e assegna pesi softmax agli stati dell’encoder. Il contesto è la somma pesata dei value. Una maschera esclude le posizioni di padding prima della softmax. Valuta il comportamento per righe interamente mascherate secondo la convenzione scelta, per evitare output indefiniti.

Nel **teacher forcing**, durante il training il decoder riceve il token target precedente. In inferenza usa i token generati. Le due condizioni possono divergere quando gli errori si propagano. Confronta la loss in teacher forcing e il comportamento durante la generazione autonoma. Sui decoder autoregressivi l’idea di mascherare il futuro ricompare come causal masking, tema del Capitolo 02. [Deep Learning, cap. 10](https://www.deeplearningbook.org/) · [Attention Is All You Need](https://arxiv.org/abs/1706.03762)

### Prossimo passo

Calcola a mano le forme e i parametri prima di guardare l’output delle librerie. Per il confronto tra sequenze, indica chiaramente cosa è stato misurato e quali conclusioni dipendono dal setup. [Esercizi 4A–4D](../esercizi.md#settimana-04)
