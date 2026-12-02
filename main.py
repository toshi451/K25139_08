from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ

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


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)