# SecureSeedGen

Genera una mnemonic BIP39 di 24 parole. / Generates a 24-word BIP39 mnemonic.

## Italiano

```bash
pip install -r requirements.txt
python SecureSeedGen.py
```

L'entropia (256 bit) viene solo dal generatore crittografico del sistema operativo, tramite il modulo `secrets` di Python.

**Attenzione:** chi conosce le 24 parole controlla il wallet. Per somme importanti usa un hardware wallet; in alternativa esegui il programma su un computer offline e scrivi le parole su carta.

### Cosa è cambiato

Le versioni precedenti (`SecureSeedGen.py` e `SecureSeedGen_v2.py`) sono state sostituite:

- usavano `random`, che non è un generatore crittografico, mescolato a ora, CPU e memoria, che sono valori prevedibili;
- passavano alla libreria un numero di byte non ammesso da BIP39;
- con bip_utils 2.14.1 terminavano con un errore, senza generare parole.

Se una versione precedente ti ha dato una mnemonic, non usarla: sposta i fondi su un wallet nuovo.

## English

```bash
pip install -r requirements.txt
python SecureSeedGen.py
```

The 256 bits of entropy come only from the operating system's cryptographic generator, through Python's `secrets` module.

**Warning:** anyone who knows the 24 words controls the wallet. For significant amounts use a hardware wallet; otherwise run this offline and write the words on paper.

Earlier versions used Python's non-cryptographic `random` module and failed with bip_utils 2.14.1. If one of them ever gave you a mnemonic, do not use it.

## Test

```bash
pip install pytest && pytest -q
```
