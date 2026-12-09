from y2026.day09.main import load_grid, cost, cell_cost

EXAMPLE_SMALL = """
F-7
|#|
L-J""".strip()

def test_cost__with_small_board():
    result = cost(load_grid(EXAMPLE_SMALL))
    assert result == 50104


def test_cell_cost__bottom_right():
    result = cell_cost((2, 25), "J")
    assert result == 26338