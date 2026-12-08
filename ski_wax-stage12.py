# === Stage 12: Смена статуса ===
# Project: SkiWax
def transition_ski_status(ski, new_status, reason):
    """
    Меняет статус лыж с проверкой допустимого перехода.

    ski - словарь с ключами 'status' и 'history'.
    new_status - строка с новым статусом.
    reason - строковая причина перехода.

    Возвращает новый словарь лыж при успешном переходе.
    При недопустимом переходе ничего не меняет и возвращает ski.
    """
    VALID_STATUSES = {
        'в работе',
        'в ожидании',
        'готов',
        'в ремонте',
        'выдано',
    }

    if new_status not in VALID_STATUSES:
        ski['error'] = 'недопустимый статус лыж: ' + str(new_status)
        return ski

    history = ski.setdefault('history', [])
    previous = ski.get('status')

    if previous is None:
        if new_status == 'в ожидании':
            ski['status'] = new_status
            history.append((reason or 'установка статуса', previous, new_status))
            return ski
        ski['error'] = 'нельзя установить статус без предыдущего'
        return ski

    ALLOWED = {
        'в работе': {'в ожидании', 'готов', 'в ремонте'},
        'в ожидании': {'в работе', 'готов', 'в ремонте'},
        'готов': {'в работе', 'выдано'},
        'в ремонте': {'в работе', 'готов'},
        'выдано': {'в работе'},
    }

    if new_status not in ALLOWED.get(previous, set()):
        ski['error'] = (
            'нельзя перейти из ' + previous +
            ' в ' + new_status +
            ': указана причина ' + str(reason)
        )
        return ski

    ski['status'] = new_status
    history.append((reason or previous + ' -> ' + new_status, previous, new_status))
    return ski


if __name__ == '__main__':
    pairs = [
        {'model': 'Nordica Doberdo', 'length': 185, 'stiffness': 8,
         'sharpened': '2024-01-15', 'status': 'в работе'},
        {'model': 'Rossignol Hero', 'length': 190, 'stiffness': 6,
         'sharpened': '2024-02-01', 'status': 'готов'},
    ]
    ski = pairs[0]
    ski = transition_ski_status(ski, 'готов', 'заточка завершена')
    ski = transition_ski_status(ski, 'выдано', 'клиент забрал')
    ski = transition_ski_status(ski, 'выдано', 'ошибка')
    for pair in pairs:
        print(pair['model'], pair['status'], pair.get('history'))
