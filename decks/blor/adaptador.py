"""Adaptador de Blor para sim.py."""
from engine import play
from scen import SCEN, cfg
from cards import C, LANDS
from decks import DECKS

SEED0 = 12345
LISTAS = DECKS
DEFAULT = "Blor 1.10"
MESAS = list(SCEN)
DEFAULT_MESAS = ["Inti B2", "B2", "B3"]   # 02/12: Inti B2 es la métrica primaria (regla de decisión)


def lista(nombre):
    return list(LISTAS[nombre])


def conoce(carta):
    return carta in C or carta in LANDS


def _one(a):
    deck, mesa, seed = a
    g = play(deck, seed, mode="goldfish" if mesa == "goldfish" else "table",
             cfg=None if mesa == "goldfish" else cfg(mesa), mull_policy="guide")
    st = g.stats
    return dict(win=bool(g.won), turn=g.win_turn if g.won else None,
                k1=st.get("kill1"), k2=st.get("kill2"), p6=st.get("p6"), p8=st.get("p8"),
                lost=g.loss if g.lost else None)
