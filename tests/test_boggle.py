import booglefinal as boggle

GRILLE = [
    ['V', 'I', 'R', 'S'],
    ['O', 'U', 'H', 'L'],
    ['R', 'R', 'N', 'E'],
    ['U', 'O', 'M', 'O'],
]


def test_bareme_officiel():
    assert [boggle.point("A" * n, 4) for n in range(3, 10)] == [1, 1, 2, 3, 5, 11, 11]


def test_mot_present_dans_la_grille():
    assert boggle.est_valide("VORM", GRILLE)
    assert boggle.est_valide("VIRS", GRILLE)


def test_mot_absent_ou_case_reutilisee():
    assert not boggle.est_valide("PUZE", GRILLE)
    assert not boggle.est_valide("VIV", GRILLE)  # le V ne peut pas servir deux fois


def test_format_word_retire_les_accents():
    assert boggle.format_word("été") == "ETE"


def test_taille_de_grille():
    assert boggle.generer_grille(7) is False
    grille = boggle.generer_grille(5)
    assert len(grille) == 5 and all(len(ligne) == 5 for ligne in grille)
