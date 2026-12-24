import pytest

import SecureSeedGen as ssg


# Vettori ufficiali BIP39 (https://github.com/trezor/python-mnemonic/blob/master/vectors.json)
@pytest.mark.parametrize("entropy, expected", [
    (b"\x00" * 32, "abandon " * 23 + "art"),
    (b"\xff" * 32, "zoo " * 23 + "vote"),
])
def test_official_vectors(entropy, expected):
    assert ssg.mnemonic_from_entropy(entropy) == expected


def test_generates_distinct_24_word_mnemonics():
    phrases = {ssg.generate_mnemonic() for _ in range(50)}
    assert len(phrases) == 50
    assert all(len(phrase.split()) == 24 for phrase in phrases)


def test_uses_system_randomness(monkeypatch):
    monkeypatch.setattr(ssg.secrets, "token_bytes", lambda size: b"\x00" * size)
    assert ssg.generate_mnemonic().endswith(" art")


def test_rejects_wrong_entropy_size():
    with pytest.raises(ValueError):
        ssg.mnemonic_from_entropy(b"\x00" * 65)
