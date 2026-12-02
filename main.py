from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    result_message = ""
    result_win_flag = False

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    if request.form.get("is_settai", None) == "on":
        if hand == None:
            hand = "rock"
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
        result_win_flag = True
        
    else:
        # リストの中からランダムに選ぶ
        cpu = random.choice(["rock", "scissor", "paper"])

        # じゃんけん処理
        if hand == cpu:
            result_message = "あいこ"
        else:
            if hand == "rock":
                if cpu == "scissor":
                    result_win_flag = True
            elif hand == "scissor":
                if cpu == "paper":
                    result_win_flag = True
            elif hand == "paper":
                if cpu == "rock":
                    result_win_flag = True

                
    if result_message != "あいこ":
        if result_win_flag:
            result_message = "{}の勝ち".format(name)
        else:
            if hand == None:
                result_message = "後出しはダメです。"
            else:
                result_message = "{}の負け".format(name)

    

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           result=result_win_flag)


@app.route('/uranai')
def uranai():
    # 占いの入力画面のテンプレートを呼び出し
    return render_template('uranai_form.html')


@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    results_table = [5, 1, 3, 2, 4]
    name = request.form.get("name", "").strip()
    if not name:
        name = "名無しさん"
    # 現在日付を yyyyMMdd 形式の整数にする例 (例: 20261116)
    today_int = int(datetime.now().strftime("%Y%m%d"))

    # ハイフン区切りの日付文字列("2005-04-01")を検証して yyyyMMdd 形式の整数にする例
    # 不正な日付や未入力の場合は ValueError が発生するため try ~ except で捕捉できます
    birthday_str = request.form.get("birthday", None)
    if not birthday_str:
        return "誕生日を入力してください。"
    try:
        birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
    except ValueError:
        return "不正な日付形式です。"
    birth_int = int(birth_date.strftime("%Y%m%d"))

    diff = abs(today_int - birth_int)
    index = (diff * len(name)) % 5
    uranai_rank = results_table[index]  # 1〜5の数値が入る


    # 占いの結果を表示するテンプレートを呼び出し
    return render_template('uranai_play.html',
                            name=name,
                            uranai_rank=uranai_rank,
                            today=today_int,
                           )



if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)