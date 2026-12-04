# Settimana 02 · MLP, backpropagation e autodiff

[Capitolo](../README.md) · [Test 02](../tests.md#test-02) · [Scheda di esercizi](../esercizi.md#settimana-02)

## Video da guardare

- **Base · Chain rule** · Segui il calcolo di una derivata rispetto a un singolo peso e annota da quali percorsi può arrivare il gradiente. Applica la stessa idea al grafo dell’esercizio **2B**. [3Blue1Brown, Backpropagation calculus (EN)](https://www.3blue1brown.com/lessons/backpropagation-calculus/)
- **Approfondimento · Autodiff da zero** · Nel video lungo concentrati sui capitoli dedicati al backward manuale e all’ordinamento topologico del grafo. Poi usa **2C–2D** per passare dal caso scalare al confronto tra tensori NumPy e PyTorch. [Andrej Karpathy, Building micrograd (EN)](https://www.youtube.com/watch?v=VMj-3S1tku0)

## Conoscenze di base

### 1. Perceptron, neurone e strato affine

Il perceptron classico valuta `w·x+b` e applica una soglia per ottenere una decisione discreta. La soglia è costante a tratti, quindi il suo gradiente è zero quasi ovunque e indefinito sulla soglia. Un neurone in una rete moderna combina una trasformazione affine con un’attivazione adatta all’apprendimento. Il bias sposta la frontiera anche quando l’input vale zero. Comporre soli strati affini produce un altro strato affine. Inserire una non linearità consente frontiere più espressive, come nell’esempio XOR.

Usa batch per righe e pesi memorizzati come in `torch.nn.Linear`.

| Simbolo | Forma | Significato |
| --- | --- | --- |
| `X` | `(B,D)` | Batch di input |
| `W₁, b₁` | `(H,D), (H,)` | Pesi e bias del livello nascosto |
| `Z₁ = XW₁ᵀ + b₁` | `(B,H)` | Preattivazioni |
| `A₁ = φ(Z₁)` | `(B,H)` | Risposta del livello nascosto |
| `W₂, b₂` | `(C,H), (C,)` | Pesi e bias di output |
| `Z₂ = A₁W₂ᵀ + b₂` | `(B,C)` | Logits per classe |

I parametri sono `HD+H+CH+C`, indipendenti dalla dimensione del batch. Per una classificazione a `C` classi usa logits e cross-entropy. Per regressione con MSE l’ultimo output è spesso lineare. Scegli target, loss e riduzione prima di confrontare le implementazioni. [Deep Learning, cap. 6](https://www.deeplearningbook.org/)

### 2. Attivazioni e forward numerico

- **ReLU** · `max(0,z)`. La derivata vale 1 sopra zero e 0 sotto zero. In zero il framework adotta una convenzione. È semplice da calcolare. Se un neurone riceve sempre preattivazioni negative, il gradiente locale resta zero.
- **GELU** · `z Φ(z)`, dove `Φ` è la CDF della normale standard. Il gate è liscio e la derivata esatta è `Φ(z)+zφ(z)`, con `φ` densità normale. Se un runtime usa un’approssimazione, verifica quale formula stai confrontando.
- **SiLU** · `z σ(z)` con `σ` sigmoide. La derivata è `σ(z)+zσ(z)(1−σ(z))`. Come GELU, mantiene risposte negative attenuate. La scelta pratica dipende anche da architettura, dtype e supporto dei kernel.

Esempio con un singolo input `[2, −1]`, pesi nascosti `[[1, 0], [1, 2]]` e bias `[0, −1]`. Le preattivazioni sono `[2, −1]` e ReLU produce `[2, 0]`. Con pesi di output `[3, −2]` e bias `0,5`, la predizione scalare è `6,5`. Ripeti il calcolo controllando che ogni riga dei pesi rappresenti un neurone. [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) · [PyTorch, funzioni di attivazione](https://docs.pytorch.org/docs/stable/nn.html#non-linear-activations-weighted-sum-nonlinearity)

### 3. Chain rule e grafo computazionale

Ogni nodo calcola un valore a partire dai genitori. Il forward conserva i valori necessari alla derivata. Il backward parte da `∂L/∂L = 1` e attraversa il grafo in ordine inverso, moltiplicando per le derivate locali. Se un valore raggiunge la loss lungo più percorsi, i contributi vanno sommati. Per `u=x²` e `L=u+3x`, il percorso via `u` contribuisce `2x` e quello diretto `3`.

Backpropagation è l’applicazione della chain rule alla rete. L’autodiff costruisce o esegue le regole locali su operazioni elementari. Le differenze finite costituiscono un controllo indipendente con errore numerico esplicito. [PyTorch, automatic differentiation](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)

## Conoscenze avanzate

### 4. Derivazione del backward a due strati

Per un layer `Z=XWᵀ+b` e gradiente a monte `D = ∂L/∂Z`, il differenziale è `dZ=dX Wᵀ+X dWᵀ+db`. Nell’accoppiamento `dL=ΣᵢⱼDᵢⱼ dZᵢⱼ` i coefficienti di `dW` danno `DᵀX`. I coefficienti di `dX` danno `DW`. Il broadcast del bias nel forward implica la somma sulle righe in backward.

| Quantità | Espressione | Forma |
| --- | --- | --- |
| `D₂` | `(softmax(Z₂)−Y)/B` per cross-entropy media, `Y` one-hot | `(B,C)` |
| `∂L/∂W₂` | `D₂ᵀ A₁` | `(C,H)` |
| `∂L/∂b₂` | `Σ_batch D₂` | `(C,)` |
| `D₁` | `(D₂ W₂) ⊙ φ′(Z₁)` | `(B,H)` |
| `∂L/∂W₁` | `D₁ᵀ X` | `(H,D)` |
| `∂L/∂b₁` | `Σ_batch D₁` | `(H,)` |
| `∂L/∂X` | `D₁ W₁` | `(B,D)` |

La media batch è già contenuta in `D₂`. Se dividi ancora i gradienti dei pesi per `B`, il confronto fallisce al crescere del batch. Prima di introdurre un optimizer, confronta separatamente forward, loss e ciascuno dei quattro gradienti. Usa forme tutte diverse quando puoi così una trasposizione accidentale emerge subito.

### 5. Reverse mode, JVP e VJP

Per `f: Rⁿ→Rᵐ`, il **JVP** propaga una direzione `v` in avanti e produce `Jv`. Il **VJP** propaga un cotangente `g` all’indietro e produce `Jᵀg` nella convenzione colonna. Una rete con moltissimi parametri e loss scalare richiede un solo sweep reverse per ottenere il gradiente. Il Jacobiano completo ha `mn` elementi ed è raramente necessario. Il reverse mode conserva intermedi e quindi scambia memoria con calcolo. Con il gradient checkpointing puoi ricomputare parte del forward durante il backward.

### 6. Autograd in pratica e diagnosi

- In PyTorch i gradienti dei leaf tensor si accumulano in `.grad`. Azzera prima del prossimo step salvo accumulo intenzionale. Se accumuli microbatch di taglia diversa, pesa i contributi rispetto al numero complessivo di esempi.
- `model.eval()` imposta il comportamento di livelli come dropout e BatchNorm. `torch.no_grad()` disabilita la registrazione delle operazioni per il backward. In validazione si usano spesso entrambi perché controllano effetti differenti.
- Una mutazione in-place può invalidare un valore memorizzato per il backward. `detach()` taglia il percorso del gradiente. Usa questi meccanismi solo quando il confine del grafo è intenzionale.
- Per riprodurre un mismatch, usa CPU, float64, input fissi, nessun dropout e stessa convenzione per ReLU, bias e riduzione. Se tutti i gradienti differiscono per lo stesso fattore, controlla prima `sum` contro `mean`.
- Verifica la parità con autograd e con differenze finite. I due controlli intercettano errori diversi quando il tuo codice e l’oracolo condividono convenzioni o assunzioni.

[Deep Learning, cap. 6](https://www.deeplearningbook.org/) · [PyTorch, automatic differentiation](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)

### Prossimo passo

Implementa un layer alla volta e conserva la tabella delle forme. Prima di procedere, spiega in inglese perché il gradiente del bias somma le righe. [Esercizi 2A–2D](../esercizi.md#settimana-02)
