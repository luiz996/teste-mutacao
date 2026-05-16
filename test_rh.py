from rh import calcular_bonus

def test_bonus_correto():
    assert calcular_bonus(5000, 5, 'DESENVOLVEDOR') == 750

def test_sem_bonus_por_tempo():
    assert calcular_bonus(5000, 1, 'DESENVOLVEDOR') == 0

def test_sem_bonus_por_cargo():
    assert calcular_bonus(5000, 5, 'GERENTE') == 0

def test_limite_2_anos():
    assert calcular_bonus(5000, 2, 'DESENVOLVEDOR') == 0    