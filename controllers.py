from fractions import Fraction
from flask import Blueprint, render_template, request, redirect, url_for

from models import STAGES, get_stage, parse_fraction_value, award_item, INVENTORY, ITEM_RARITIES

main = Blueprint('main', __name__)


@main.route('/')
def home():
    return render_template('home.html', stages=STAGES, rarities=ITEM_RARITIES)


@main.route('/fase/<int:level>')
def fase(level: int):
    stage = get_stage(level)

    if not stage:
        return redirect(url_for('main.home'))

    return render_template(
        'fase.html',
        stage=stage,
        rarities=ITEM_RARITIES
    )


@main.route('/avaliar', methods=['POST'])
def avaliar():
    stage_level = int(request.form.get('stage', 0))
    stage = get_stage(stage_level)

    if not stage:
        return redirect(url_for('main.home'))

    correct = 0
    errors = []

    for index, question in enumerate(stage['questions'], start=1):
        answer_text = request.form.get(f'answer_{index}', '')
        user_value = parse_fraction_value(answer_text)
        expected_value = question['answer']

        if user_value == expected_value:
            correct += 1
        else:
            errors.append({
                'question': question['prompt'],
                'expected': str(expected_value),
                'given': answer_text or 'sem resposta'
            })

    item = None

    if correct == len(stage['questions']):
        item = award_item(stage_level)

    return render_template(
        'resultado.html',
        stage=stage,
        correct=correct,
        total=len(stage['questions']),
        item=item,
        errors=errors,
        inventory=INVENTORY,
        rarities=ITEM_RARITIES,
    )


@main.route('/inventario')
def inventario():
    grouped = {
        'epic': [],
        'rare': [],
        'common': [],
    }

    for item in INVENTORY:
        grouped[item['rarity']].append(item)

    return render_template(
        'inventario.html',
        grouped=grouped,
        rarities=ITEM_RARITIES
    )


#crud: de fases

@main.route('/fases/nova', methods=['GET', 'POST'])
def nova_fase():

    if request.method == 'POST':

        novo_level = len(STAGES) + 1

        STAGES.append({
            'level': novo_level,
            'name': request.form['name'],
            'description': request.form['description'],
            'reward': request.form['reward'],
            'rarity': request.form['rarity'],
            'questions': []
        })

        return redirect(url_for('main.home'))

    return render_template('nova_fase.html')


@main.route('/fases/editar/<int:level>', methods=['GET', 'POST'])
def editar_fase(level):

    stage = get_stage(level)

    if not stage:
        return redirect(url_for('main.home'))

    if request.method == 'POST':

        stage['name'] = request.form['name']
        stage['description'] = request.form['description']
        stage['reward'] = request.form['reward']
        stage['rarity'] = request.form['rarity']

        return redirect(url_for('main.home'))

    return render_template(
        'editar_fase.html',
        stage=stage
    )


@main.route('/fases/excluir/<int:level>')
def excluir_fase(level):

    stage = get_stage(level)

    if stage:
        STAGES.remove(stage)

    return redirect(url_for('main.home'))