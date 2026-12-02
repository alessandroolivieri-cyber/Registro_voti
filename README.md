# Registro Voti

Libreria Python per la gestione dei voti scolastici.

## Funzionalità

Il progetto contiene le seguenti funzioni:

- `media(voti)`: calcola la media dei voti.
- `voto_valido(v)`: verifica se un voto è compreso tra 1 e 10.
- `esito(voti)`: stabilisce se uno studente è promosso o insufficiente.
- `voto_massimo(voti)`: restituisce il voto massimo.
- `voto_minimo(voti)`: restituisce il voto minimo.

## Installazione

Clonare il repository:

    git clone https://github.com/TUO_USERNAME/registro-voti.git

Entrare nella cartella:

    cd registro-voti

Installare le dipendenze:

    pip install -r requirements.txt

## Esecuzione dei test

    pytest

## Test con copertura

    pytest --cov=registro --cov-report=term-missing --cov-fail-under=80

## Report HTML

    pytest --cov=registro --cov-report=html

Il report si trova nella cartella htmlcov.

## Pipeline CI/CD

La pipeline GitHub Actions verifica automaticamente:

- Python 3.10
- Python 3.11
- Python 3.12
- Ubuntu
- Windows

La copertura minima richiesta è dell'80%.

## Stato della pipeline

![CI Pipeline](https://github.com/TUO_USERNAME/registro-voti/actions/workflows/ci.yml/badge.svg)

## Autori

- Studente A
- Studente B