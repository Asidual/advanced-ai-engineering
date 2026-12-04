"""Implementazioni da completare per il laboratorio della settimana 01."""


def matvec(matrix, vector):
    """Moltiplica una matrice non vuota per un vettore compatibile.

    Restituisci una lista. Dimensioni incompatibili o righe irregolari
    devono produrre ValueError.
    """
    raise NotImplementedError


def matmul(left, right):
    """Moltiplica due matrici rettangolari non vuote.

    Restituisci liste di righe. Dimensioni incompatibili o righe irregolari
    devono produrre ValueError.
    """
    raise NotImplementedError


def mse(predictions, targets):
    """Restituisci (loss media, gradiente rispetto alle predizioni).

    Gli input sono vettori non vuoti della stessa lunghezza.
    """
    raise NotImplementedError


def cross_entropy(logits, labels):
    """Restituisci (loss media, gradiente rispetto ai logits).

    I logits sono un batch non vuoto di righe rettangolari, con almeno due
    classi. Le label sono interi in [0, numero_classi), uno per riga.
    Una label o una struttura fuori contratto deve produrre ValueError.
    """
    raise NotImplementedError
