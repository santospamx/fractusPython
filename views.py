def show_welcome():
    print('\n=== Fr∆ctus: Jogo de Frações ===')
    print('Aprenda frações e ganhe itens ao completar fases.')
    print('')


def show_stage_menu(stages):
    print('Fases disponíveis:')
    for stage in stages:
        print(f" {stage['level']} - {stage['name']}: {stage['description']}")
        print(f"     Recompensa: {stage['reward']} ({stage['rarity'].capitalize()})")
    print(' 0 - Sair')
    print('')


def show_stage_questions(stage, index, prompt):
    print(f"\nQuestão {index}")
    return input(f"{prompt} ")


def show_results(stage, correct, total, item, errors, inventory, rarities):
    print(f"\nResultado da {stage['name']}: {correct}/{total} acertos.")
    if correct == total:
        print('Parabéns! Você ganhou o item:')
        print(f" - {item['name']} ({rarities[item['rarity']]})")
    else:
        print('Você não acertou todas as questões. Reveja os erros:')
        for error in errors:
            print(f" - {error['question']} | sua resposta: {error['given']} | correta: {error['expected']}")

    print(f"\nItens no inventário: {len(inventory)}")
    if inventory:
        show_inventory(inventory, rarities)
    print('\n' + '=' * 40 + '\n')


def show_inventory(inventory, rarities):
    grouped = {'epic': [], 'rare': [], 'common': []}
    for item in inventory:
        grouped[item['rarity']].append(item)

    print('Inventário:')
    for rarity in ('epic', 'rare', 'common'):
        items = grouped[rarity]
        if items:
            print(f" {rarities[rarity]}:")
            for item in items:
                print(f"   - {item['name']} (Fase {item['level']})")
    print('')


def show_invalid_option():
    print('Opção inválida. Tente novamente.\n')
