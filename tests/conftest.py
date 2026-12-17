import pytest

from jarvis.config import Config


@pytest.fixture
def config() -> Config:
    return Config(
        profil="leger",
        hote="http://localhost:11434",
        keep_alive="5m",
        modele="modele-test",
        contexte=2048,
        reflexion=False,
        voix=False,
        animations="simplifiees",
    )
