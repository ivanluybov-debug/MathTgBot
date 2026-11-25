import pytest

# !!! ВНИМАНИЕ !!!
# Замените 'solver_logic' на имя модуля, где хранится ваш класс SimpleSolver.
# Если ваш файл называется solver_logic.py, то импорт будет такой:
try:
    from internal.service.solvers.simple_solver import SimpleSolver
except ImportError:
    print("!!! ОШИБКА ИМПОРТА !!!")
    print("Убедитесь, что вы заменили 'solver_logic' на правильное имя модуля.")
    raise


# =========================================================
# ТЕСТЫ К КЛАССУ SIMPLE SOLVER
# Используем фикстуры для создания экземпляра класса перед каждым тестом.
# =========================================================


@pytest.fixture
def solver():
    """Фикстура, которая инициализирует и возвращает экземпляр SimpleSolver."""
    return SimpleSolver()


class TestSimpleSolver:
    # -------------------------------------------------------------
    # ТЕСТЫ search_private_op (Поиск и замена операции)
    # -------------------------------------------------------------

    def test_search_private_op_1(self, solver):
        problem = ["1", "+", "2", "+", "3", "+", "4", "*", "5", "+", "6"]
        expected = ["1", "+", "2", "+", "3", "+", "20", "+", "6"]
        assert solver._search_private_op(problem) == expected

    def test_search_private_op_2(self, solver):
        problem = ["2", "+", "7", "*", "3", "+", "4", "/", "2", "-", "6"]
        expected = ["2", "+", "21", "+", "2", "-", "6"]
        assert solver._search_private_op(problem) == expected

    def test_search_multiplication(self, solver):
        """Тест успешного поиска и замены умножения."""
        problem = ["5", "*", "10"]
        expected = ["50"]  # Ожидаемый результат от вашей внутренней логики
        assert solver._search_private_op(problem) == expected

    def test_search_division(self, solver):
        """Тест успешного поиска и замены деления."""
        problem = ["9", "/", "3"]
        expected = ["3"]
        assert solver._search_private_op(problem) == expected

    def test_search_non_eligible_operation(self, solver):
        """Тест случая, когда операция не * или / (например, сложение)."""
        # Здесь мы тестируем ваше ожидаемое поведение: вернуть исходный список.
        problem = ["2", "+", "3"]
        expected = problem
        assert solver._search_private_op(problem) == expected

    # -------------------------------------------------------------
    # ТЕСТЫ solve (Основной метод вычисления)
    # -------------------------------------------------------------

    def test_solve_1(self, solver):
        problem = ["2", "+", "7", "*", "3", "+", "4", "/", "2", "-", "6"]
        expected = "19"
        assert solver.solve(problem) == expected

    def test_solve_2(self, solver):
        problem = ["1", "+", "2", "+", "3", "+", "4", "*", "5", "+", "6"]
        expected = "32"
        assert solver.solve(problem) == expected
