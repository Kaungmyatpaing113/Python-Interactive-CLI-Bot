import datetime as dt
import random as r

def calculation(a, b):
    return a * b

def greet_user(name):
    hour = dt.datetime.now().hour
    if 5 <= hour < 12:
        greeting = "Good Morning"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon"
    else:
        greeting = "Good Evening" 
    return f"{greeting}, {name}!"

def guess_num(user_num):
    random_num = r.randint(1, 20)
    if user_num == random_num:
        print(f"🎉 おめでとうございます！\nシステムも {random_num} を選びました。大正解です！")
    else:
        print(f"😢 残念！\nシステムが選んだのは {random_num} でした。")

def split_bill(bill, person):
    return bill / person

# 占い用の辞書（Dictionary）
color_fortunes = {
   "赤": "🔥 赤 - エネルギーと情熱の一日。挑戦を恐れず前進しよう！",
   "青": "💧 青 - 冷静さがカギ。集中力を保てば成果が出るよ。",
   "緑": "🌿 緑 - 自然とつながる日。リラックスして、心に余裕を持ってね。",
   "金色": "💰 金色 - 金運アップ！お金に関する良いニュースがあるかも。",
   "銀色": "🌙 銀色 - 直感が冴える日。信じる心を大切にして。",
   "桃色": "🌸 桃色 - 愛と優しさのパワーが高まるよ。素敵な出会いに期待！",
   "紫": "🔮 紫 - ひらめきのチャンス。新しいアイデアをメモしておこう。",
   "茶色": "🪵 茶色 - 安定と安心の一日。自分のペースで進もう。",
   "黒": "🖤 黒 - クールで知的な印象がUP。ファッションに取り入れてみて。",
   "白": "🤍 白 - 新しいスタートにぴったりな日。素直な気持ちを大事に。"
}

def main():
    print("Hello and Welcome to my bot! \n")
    user_name = input("名前を入力してください: ")
    print(greet_user(user_name))

    menu = """
=== メニュー ===
1 : ナンバー予測ゲーム
2 : かけ算スキルテスト
3 : 明日のラッキーカラー占い
4 : 割り勘計算
5 : 終了
================
"""
    running = True
    while running:
        print(menu)
        try:
            choice_activity = int(input("1 から 5 の間で選んでください: "))
        except ValueError:
            print(" 数字(1から5)を入力してください。\n")
            continue

        match choice_activity:
            case 1:
                print("\n--- ナンバー予測ゲーム ---")
                print("1 から 20 までの好きな数字を入力してください。")
                try:
                    your_num = int(input("ナンバーを予測してください: "))
                    guess_num(your_num)
                except ValueError:
                    print(" 正しい数字を入力してください！")
            
            case 2:
                print("\n--- かけ算スキルテスト ---")
                try:
                    num1 = r.randint(2, 11)
                    num2 = r.randint(10, 51)
                    print(f"問題: {num1} × {num2} はいくつになりますか？")    
                    total = calculation(num1, num2)
                    user_input = int(input("答えを入力してください: "))

                    if user_input == total:
                        print(f" さすが {user_name} さん！正解です。")
                    else:
                        print(f" 残念ながら正解は {total} です。")
                except ValueError:
                    print(" 正しい数字を入力してください！")
                    
            case 3:
                print(f"\n--- {user_name}さんの明日のラッキーカラー ---")  
                lucky_col = r.choice(list(color_fortunes.keys()))
                print(f"明日のラッキーカラーは【{lucky_col}】です！\n{color_fortunes[lucky_col]}")
                
            case 4:
                print("\n--- 割り勘計算 ---")
                try:
                    person = int(input("人数を入力してください: "))
                    total_bill = int(input("金額を入力してください: "))
                    average_bill = split_bill(total_bill, person)
                    print(f" 一人当たりの金額は ¥{average_bill:.2f} です。")
                except ZeroDivisionError:
                    print(" 人数は1人以上にしてください。")
                except ValueError:
                    print(" 数字のみを入力してください。")
                    
            case 5:
                print("ご利用いただきありがとうございました。")
                break
                
            case _:
                print("⚠️ 1 から 5 の間で選んでください。")
                continue

        # 小文字に変換して比較する（y 以外なら終了）
        play_again = input("\n続けますか？ (y/n): ")
        if play_again.lower() != "y":
            print("ありがとうございました。システムを終了します。")
            running = False

# プログラムの実行開始点
if __name__ == "__main__":
    main()