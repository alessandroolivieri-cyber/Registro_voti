def media(voti):
    """Calcola la media aritmetica arrotondata a 2 decimali."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")

    return round(sum(voti) / len(voti), 2)


def voto_valido(v):
    """Controlla se un voto è compreso tra 1 e 10."""
    return isinstance(v, (int, float)) and not isinstance(v, bool) and 1 <= v <= 10


def esito(voti):
    """Restituisce Promosso o Insufficiente in base alla media."""
    if media(voti) >= 6:
        return "Promosso"

    return "Insufficiente"


def voto_massimo(voti):
    """Restituisce il voto più alto."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")

    return max(voti)


def voto_minimo(voti):
    """Restituisce il voto più basso."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")

    return min(voti)