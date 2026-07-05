import random;

n:int = 1
m:int = 0
while(n > m):
    print("最小数 n は 最大数 m より小さい値を入力してください.")
    n = int(input("範囲の最小数 n を入力してください...\n"))
    print("最小数が入力されました.")
    m = int(input("範囲の最大数 m を入力してください...\n"))
    print("最大数が入力されました.")

answer:int = random.randint(n, m)
print("乱数を生成しました.")

i = 5
trial_num = i
print(f'{i} 回以内に答えを当ててください')
while(i > 0):
    input_ans:int = int(input("Guess the Number!!\n"))
    if(input_ans == answer): break
    else: print("残念! もう一度挑戦してみましょう!")
    i -= 1

if(input_ans == answer): print("おめでとうございます! 正解です!!")
else: print(f'残念! {trial_num} 回以内に当てられませんでした...')