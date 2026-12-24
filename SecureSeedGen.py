"""SecureSeedGen: genera una mnemonic BIP39 di 24 parole.

I 256 bit di entropia arrivano solo dal generatore crittografico del sistema
operativo (modulo `secrets`). Il checksum lo calcola la libreria BIP39.
"""

import secrets
import sys

from bip_utils import Bip39MnemonicGenerator, Bip39MnemonicValidator

ENTROPY_BYTES = 32  # 256 bit = 24 parole


def mnemonic_from_entropy(entropy: bytes) -> str:
    """Converte 32 byte di entropia in 24 parole BIP39 e ne verifica il checksum."""
    if len(entropy) != ENTROPY_BYTES:
        raise ValueError(f"Servono {ENTROPY_BYTES} byte di entropia, ricevuti {len(entropy)}.")
    mnemonic = Bip39MnemonicGenerator().FromEntropy(entropy).ToStr()
    if not Bip39MnemonicValidator().IsValid(mnemonic):
        raise ValueError("La mnemonic generata non è valida.")
    return mnemonic


def generate_mnemonic() -> str:
    return mnemonic_from_entropy(secrets.token_bytes(ENTROPY_BYTES))


def main() -> int:
    print(generate_mnemonic())
    print("Scrivila su carta: non salvarla in file, foto o chat.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
