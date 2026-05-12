from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = 'random_mini_games_final_fixed'

@app.route('/')
def index():
    if 'p_score' not in session: session['p_score'] = 0
    if 'b_score' not in session: session['b_score'] = 0
    if 'mode' not in session: session['mode'] = 'classic'
    return render_template('index.html', p_score=session['p_score'], b_score=session['b_score'],
                           mode=session['mode'], res_dice="", res_rps="", res_guess="")

@app.route('/set_mode/<new_mode>')
def set_mode(new_mode):
    session['mode'] = new_mode
    return redirect(url_for('index'))

@app.route('/reset_score')
def reset_score():
    session['p_score'] = 0
    session['b_score'] = 0
    return redirect(url_for('index'))

@app.route('/play', methods=['POST'])
def play():
    game_type = request.form.get('game_type')
    res_dice, res_rps, res_guess = "", "", ""
    show_anim = False
    mode = session.get('mode', 'classic')

    if game_type == 'dice':
        show_anim = True
        u, c = random.randint(1, 6), random.randint(1, 6)
        if u > c:
            res_dice = f"Твои: {u}, мои: {c}. Ты победил!"; session['p_score'] += 1
        elif u < c:
            res_dice = f"Твои: {u}, мои: {c}. Я победил!"; session['b_score'] += 1
        else: res_dice = f"Ничья! У обоих {u}"

    elif game_type == 'rps':
        user = request.form.get('choice')
        opts = ['Камень', 'Ножницы', 'Бумага'] if mode == 'classic' else ['Пила', 'Гвоздь', 'Бумага']
        comp = random.choice(opts)
        if user == comp: res_rps = f"Ничья! Оба выбрали {user}"
        else:
            wins = {'Камень': 'Ножницы', 'Ножницы': 'Бумага', 'Бумага': 'Камень',
                    'Пила': 'Гвоздь', 'Гвоздь': 'Бумага', 'Бумага': 'Пила'}
            actions = {
                'Камень': 'разбивает Ножницы', 'Ножницы': 'режут Бумагу', 'Бумага': 'завертывает Камень',
                'Гвоздь': 'протыкает Бумагу', 'Бумага': 'сворачивает Пилу', 'Пила': 'распиливает Гвоздь'
            }
            if wins[user] == comp:
                res_rps = f"Ты победил! {user} {actions[user]}"; session['p_score'] += 1
            else:
                res_rps = f"Я победил! {comp} {actions[comp]}"; session['b_score'] += 1

    elif game_type == 'guess':
        try:
            num = int(request.form.get('number', 0)); comp = random.randint(1, 10)
            if num == comp:
                res_guess = f"Победа! Я тоже загадал {comp}"; session['p_score'] += 1
            else:
                res_guess = f"Мимо! Я загадал {comp}"; session['b_score'] += 1
        except: res_guess = "Ошибка ввода"

    return render_template('index.html', p_score=session['p_score'], b_score=session['b_score'],
                           res_rps=res_rps, res_dice=res_dice, res_guess=res_guess, show_anim=show_anim, mode=mode)

if __name__ == '__main__':
    app.run(debug=True)
