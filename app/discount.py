import os
def final_price(amount: int) -> int:
    """Возвращает сумму заказа со скидкой.

    amount <= 0     -> ValueError
    amount >= 5000  -> скидка 5 %
    иначе           -> скидки нет
    Результат округляется вниз до целого рубля.
    """
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть больше нуля")
    if amount >= 5000:
        return amount * 95 // 100
    return amount
