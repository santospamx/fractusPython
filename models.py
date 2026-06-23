from fractions import Fraction

ITEM_RARITIES = {
    'common': 'Comum',
    'rare': 'Raro',
    'epic': 'Épico',
}

INVENTORY = []

STAGES = [
    {
        'level': 1,
        'name': 'Fase 1',
        'description': 'Frações simples para ganhar confiança.',
        'reward': 'Medalha de Fração Comum',
        'rarity': 'common',
        'questions': [
            {'prompt': '1/2 + 1/3 = ?', 'answer': Fraction(5, 6)},
            {'prompt': '3/4 - 1/4 = ?', 'answer': Fraction(1, 2)},
            {'prompt': '2/3 * 3/4 = ?', 'answer': Fraction(1, 2)},
        ],
    },
    {
        'level': 2,
        'name': 'Fase 2',
        'description': 'Frações com denominadores diferentes e comparação.',
        'reward': 'Relógio de Fração Raro',
        'rarity': 'rare',
        'questions': [
            {'prompt': '2/5 + 3/10 = ?', 'answer': Fraction(7, 10)},
            {'prompt': '5/6 - 1/3 = ?', 'answer': Fraction(1, 2)},
            {'prompt': '4/9 + 1/3 = ?', 'answer': Fraction(7, 9)},
        ],
    },
    {
        'level': 3,
        'name': 'Fase 3',
        'description': 'Mistura de adição, subtração e multiplicação.',
        'reward': 'Escudo de Fração Épico',
        'rarity': 'epic',
        'questions': [
            {'prompt': '3/4 + 2/3 = ?', 'answer': Fraction(17, 12)},
            {'prompt': '7/8 - 1/6 = ?', 'answer': Fraction(11, 24)},
            {'prompt': '2/5 * 5/8 = ?', 'answer': Fraction(1, 4)},
        ],
    },
]


def get_stage(level: int):
    return next((stage for stage in STAGES if stage['level'] == level), None)


def parse_fraction_value(value: str):
    try:
        normalized = value.strip().replace(' ', '')
        if '/' in normalized:
            numerator, denominator = normalized.split('/')
            return Fraction(int(numerator), int(denominator))
        return Fraction(int(normalized), 1)
    except (ValueError, ZeroDivisionError):
        return None


def award_item(level: int):
    stage = get_stage(level)
    if not stage:
        return None

    item = {
        'level': level,
        'name': stage['reward'],
        'rarity': stage['rarity'],
    }
    INVENTORY.append(item)
    return item
