from aiogram.fsm.state import StatesGroup, State


class SolveStates(StatesGroup):
    waiting_for_answer = State()