"""〇クイズアプリ
CSVに問題、選択肢などをまとめてPythonで読み込む。
例：日本で一番高い山は？
1：武甲山　2：富士山　3：羊蹄山
（ユーザーが2と入力したら正解。そうでなければ正解を表示する(正解は富士山です)）
クイズをいくつか用意してランダムで出るようにしよう。
（資格試験アプリや、歴史クイズなどいろんなものが作れます）
"""

# import random
#ファイルを読み込む
#今回のCSVはA列に問題、BCD列に選択肢、E列に正解が入っています
#問題文シャッフルは複雑になるのでシンプルに
#とりあえず単語が全部入ったデータを作る（辞書とかリストとか）
q= [] #問題用
c= [] #選択用
a= [] #正解用
ex=[] #例文
count = 0 #正答を数える

with open("idioms_quiz.csv","r",encoding="UTF-8") as fp:
    for val in fp:
        temp = val.strip().split(",")
        q.append(temp[0]) #問題文のリストを作る
        c.append(temp[1:4]) #3択
        a.append(temp[4]) #正解のリストを作る
        ex.append(temp[5])  #例文のリスト
# with文終了。

q_count=0  #不正解含む回答数 #1回目は0,2回目は1
for val in q:
    print("----------英語慣用句クイズです。----------")
    print(f"例文：{ex[q_count]}")
    print(f"問題：この文の「{val}」はどういう意味でしょう？")
    print(c[q_count])
    answer = input("上記から正しい意味のものを1つ選んで入力してください。:")
    answer_up = answer.upper() # 入力値を大文字に変換
    if answer_up == a[q_count]:
        print("正解")
        count += 1
    else:
        print(f"不正解。正解は{a[q_count]}")
    q_count += 1

print(f"{count}/{q_count}問正解しました。")