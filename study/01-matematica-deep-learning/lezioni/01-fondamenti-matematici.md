# Settimana 01 · Fondamenti matematici

[Capitolo](../README.md) · [Test 01](../tests.md#test-01) · [Scheda di esercizi](../esercizi.md#settimana-01)

## Video da guardare

- **Base · Matrici** · Osserva dove vanno i vettori della base e come le colonne della matrice descrivono la trasformazione. Poi svolgi **1A** scrivendo le forme prima dei conti. [3Blue1Brown, Linear transformations and matrices (EN)](https://www.3blue1brown.com/lessons/linear-transformations/)
- **Approfondimento · SVD** · Segui il ruolo dei vettori singolari destri e sinistri e collega i valori singolari all’errore di approssimazione nell’esercizio **1C**. [MIT OpenCourseWare, Gilbert Strang, Singular value decomposition (EN)](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-29-singular-value-decomposition/)
- **Approfondimento · Cross-entropy** · Segui come varia la penalità quando scende la probabilità della classe vera. Poi riprendi **1D** per derivare il gradiente sui logits. [StatQuest, Neural Networks Part 6: Cross Entropy (EN)](https://www.youtube.com/watch?v=6ArSys5qHAU)

## Conoscenze di base

### 1. Scalare, vettore, matrice e tensore

Una grandezza senza assi, come una loss, è uno **scalare**. Un vettore ha un asse, una matrice due. Un batch di sequenze di embedding è spesso rappresentato da un tensore `(B, T, D)`, con `B` esempi, `T` posizioni per esempio e `D` feature per posizione. Il **rank del tensore** inteso come numero di assi è distinto dal **rango di una matrice**, che misura il numero di direzioni linearmente indipendenti. Il `dtype` determina rappresentazione, precisione e costo in memoria. Annota anche cosa rappresenta ogni asse.

Una somma elemento per elemento richiede forme compatibili. Il broadcasting confronta gli assi da destra e consente di espandere un asse di lunghezza 1. Se `Z` ha forma `(B, H)`, un bias `b` di forma `(H,)` si aggiunge a ogni riga. Un vettore con forma `(B,)` si allinea all’ultimo asse: per un valore per esempio usa `(B, 1)`. Un test con `B ≠ H` aiuta a scoprire scambi tra assi. Per una riduzione, decidi prima quali assi devono sopravvivere.

### 2. Prodotti, trasposizione e norme

Il prodotto scalare è `x · y = Σᵢ xᵢ yᵢ`. Per `A(m, n)` e `x(n,)` ogni componente di `Ax` è il prodotto scalare della riga corrispondente di `A` per `x`. Per `A(m, n)` e `B(n, p)`, `(AB)ᵢⱼ = Σₖ Aᵢₖ Bₖⱼ` e la forma è `(m, p)`. La moltiplicazione elemento per elemento conserva gli assi compatibili. La trasposizione scambia righe e colonne, e `(AB)ᵀ = BᵀAᵀ`.

Esempio svolto con una matrice 2×2. Le righe di `A = [[1, 2], [-1, 3]]` applicate a `x = [4, 1]` danno `1·4 + 2·1 = 6` e `−1·4 + 3·1 = −1`. Per calcolare `AB`, ripeti lo stesso procedimento per ogni colonna di `B`. La norma L2 di `x` è `√(Σᵢ xᵢ²)`. Il coseno normalizza il prodotto scalare dividendo per il prodotto delle norme ed è indefinito se una norma è zero. [Mathematics for Machine Learning, cap. 2 e 3](https://mml-book.github.io/)

### 3. Derivate, gradienti e prima funzione di costo

Una derivata parziale misura la variazione locale rispetto a una coordinata tenendo ferme le altre. Il gradiente di una funzione scalare raccoglie queste derivate. Per un piccolo spostamento `δ`, la variazione di primo ordine è `∇f(x) · δ`. La discesa del gradiente aggiorna i parametri con `θ ← θ − η∇f(θ)`. Il learning rate `η` stabilisce quanto fidarsi dell’approssimazione locale.

Per la predizione scalare `ŷ`, la loss `(ŷ−y)²` ha derivata `2(ŷ−y)`. Se `ŷ = 2` e `y = 5`, la loss vale 9 e il gradiente vale −6. Su un batch di `N` scalari, la MSE è `Σᵢ(ŷᵢ−yᵢ)²/N` e il gradiente rispetto a ogni predizione si divide per `N`. Se hai anche più output per esempio, specifica se la media copre il batch o tutti gli elementi. [Mathematics for Machine Learning, cap. 5](https://mml-book.github.io/)

### 4. Probabilità per il training

La probabilità condizionata è `P(A|B) = P(A∩B)/P(B)` per `P(B)>0`. Bayes riorganizza la stessa congiunta come `P(A|B) = P(B|A)P(A)/P(B)`. L’aspettativa discreta `E[g(X)] = Σₓ p(x)g(x)` è una media pesata. Distinguere indipendenza e indipendenza condizionata è essenziale quando scegli quali termini puoi fattorizzare.

La likelihood `p(dati|θ)` valuta parametri diversi sugli stessi dati osservati. Con esempi indipendenti condizionatamente a `θ`, il prodotto delle likelihood individuali diventa una somma nel log. Per una classificazione con probabilità `p(yᵢ|xᵢ,θ)`, minimizzare la media di `−log p(yᵢ|xᵢ,θ)` equivale alla maximum likelihood estimate (MLE) nelle stesse condizioni. Per una Bernoulli, massimizzare `k log p + (n−k)log(1−p)` dà `p̂ = k/n`, inclusi i casi al bordo `k=0` e `k=n`. [Mathematics for Machine Learning, cap. 6 e 8](https://mml-book.github.io/)

## Conoscenze avanzate

### 5. Rango, autovalori e SVD

Un autovettore `v` non nullo di una matrice quadrata soddisfa `Av = λv`. Per una matrice simmetrica reale puoi usare una base ortonormale di autovettori. Per una matrice rettangolare `A(m,n)`, la SVD ridotta `A = UΣVᵀ` ha forme `(m,r), (r,r), (r,n)` con `r = min(m,n)`. I valori singolari `σᵢ ≥ 0` descrivono l’amplificazione lungo le direzioni di `V`. `σᵢ²` sono gli autovalori non nulli di `AᵀA`, con zeri aggiunti se necessario.

Il rango matematico conta i valori singolari non nulli. Il rango numerico dipende dalla tolleranza. Tenere solo le prime `k` componenti fornisce la migliore approssimazione di rango al più `k` in norma di Frobenius, con errore `√(Σ_{i>k}σᵢ²)`. Questo collega decomposizioni, riduzione di dimensionalità e intuizione per gli aggiornamenti a basso rango, come LoRA. Su una matrice invertibile il rapporto `σmax/σmin` misura il condizionamento in norma 2. Direzioni con un valore singolare molto piccolo possono amplificare perturbazioni durante l’inversione. [Mathematics for Machine Learning, cap. 4 e 10](https://mml-book.github.io/)

### 6. Jacobiano, Hessiana e differenze finite

Per `f: Rⁿ → Rᵐ` usa il Jacobiano `Jᵢⱼ = ∂fᵢ/∂xⱼ` con forma `(m,n)`. La chain rule compone due Jacobiani nell’ordine della composizione. Per una loss scalare il gradiente propagato attraverso `f` è `Jᵀg` se `g` è un gradiente colonna. La Hessiana di una funzione scalare è `Hᵢⱼ = ∂²L/∂xᵢ∂xⱼ`. Descrive la curvatura locale e con derivate seconde continue è simmetrica. Per `L(w) = ‖Xw−y‖²/B`, il gradiente è `2Xᵀ(Xw−y)/B` e la Hessiana è `2XᵀX/B`, semidefinita positiva.

Per controllare un gradiente usa `[L(θ+h eᵢ)−L(θ−h eᵢ)]/(2h)`. Per funzioni abbastanza lisce il termine di troncamento è di ordine `h²`. Diminuire troppo `h` aumenta l’errore da cancellazione e arrotondamento. Usa float64, prova più scale, disattiva la casualità e mantieni identici gli altri parametri. Vicino a uno spigolo come ReLU in zero, la differenza attraversa due regioni e può non coincidere con la convenzione scelta dall’autodiff. Confronta errore assoluto e relativo. [Deep Learning, cap. 4 e 6](https://www.deeplearningbook.org/)

### 7. Entropia, cross-entropy, KL e stabilità

Per distribuzioni discrete, `H(p) = −Σᵢ pᵢ log pᵢ` misura l’incertezza media. `H(p,q) = −Σᵢ pᵢ log qᵢ` misura il costo atteso quando usi `q` per eventi distribuiti come `p`. `D_KL(p‖q) = Σᵢ pᵢ log(pᵢ/qᵢ) = H(p,q)−H(p)`. La KL è asimmetrica e diventa infinita se `pᵢ>0` e `qᵢ=0`. I log naturali danno nats.

Con logits `z` e classe vera `y`, la loss è `logsumexp(z)−zᵧ`. Per calcolarla, sottrai `m = max(z)` prima di esponenziare e scrivi la loss come `log Σⱼ exp(zⱼ−m) − (zᵧ−m)`. Aggiungere una costante comune ai logits conserva le probabilità e la loss. Derivando `logsumexp` ottieni la softmax `pⱼ`, mentre derivando `−zᵧ` ottieni `−1ⱼ₌ᵧ`. Il gradiente per un esempio è quindi `p − one_hot(y)`, diviso per la dimensione del batch quando la riduzione è la media. L’input di `CrossEntropyLoss` in PyTorch è il tensore dei logits. [Deep Learning, cap. 3](https://www.deeplearningbook.org/) · [PyTorch CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.loss.CrossEntropyLoss.html)

### Prossimo passo

Completa prima prodotti e forme. Passa poi alle derivate e al controllo numerico una volta che sai spiegare quali quantità sono scalari e quali sono vettori. [Esercizi 1A–1D](../esercizi.md#settimana-01)
