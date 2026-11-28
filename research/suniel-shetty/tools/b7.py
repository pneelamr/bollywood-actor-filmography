# Phase 3 batch 7: PERSON-271..315 = b7a (article rows) + b7b (search and credit-only rows). build5.py assigns SOURCE ids from 616.
import b7a, b7b
ART = "Collaborator article; downloaded as raw wikitext."
SRN = "Search of Wikipedia film-article infoboxes and casts; the person has no article of their own."
ORDER = ["harris", "ws276", "hriday", "imtiyaz", "indra", "ishita", "ismail", "jackky", "jaideep", "jatinlalit", "ws289", "ws290", "ws291",
         "jdc", "jeeva", "ws295", "ws296", "ws297", "ws298", "ws299", "kabir", "kader", "kailash", "karan", "ws306", "razdan", "duggal",
         "karthik", "kavin", "bhagyaraj", "ws315"]
ALL = {**b7a.SRC_A, **b7b.SRC_B}
assert set(ORDER) == set(ALL), set(ALL) ^ set(ORDER)
SRC = [(k,) + tuple(ALL[k]) for k in ORDER]
SRC = [x if x[0] != "kavin" else x + ({"notes": "Article on an actor of this name, cited for the only Kavin Dave on Wikipedia; it records no writing credit, so the identification with Ruslaan's screenwriter is unconfirmed. Downloaded as raw wikitext."},) for x in SRC]
H = {**b7a.H, **b7b.H}
