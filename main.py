import tkinter as tk

ONE_FEET, ONE_INCH = 30.48, 2.54

root = tk.Tk()
root.title("フィート & インチ 変換器") # ウィンドウ名
root.geometry("400x200")

headline = tk.Label(text="フィート & インチ 変換器", font=("default", 22)) # 見出し
headline.pack() # 見出しの配置

frame = tk.Frame()
frame.pack()

# 入力部分

# 結果設定用関数
def set_result(result: str):
    result_text.config(text=f"結果: {result}")

# 長さの計算
def calc_length():
    try:
        feet, inch = map(float, (feet_input.get(), inch_input.get()))
    except ValueError:
        set_result("入力が不正です。")
        return

    result = feet * ONE_FEET + inch * ONE_INCH
    set_result(f"{round(result, 3)}cm")

feet_label = tk.Label(frame, text="フィート")
feet_label.grid(column=0, row=0)

feet_input = tk.Entry(frame)
feet_input.grid(column=0, row=1)

inch_label = tk.Label(frame, text="インチ")
inch_label.grid(column=1, row=0)

inch_input = tk.Entry(frame)
inch_input.grid(column=1, row=1)

result_text = tk.Label()
result_text.pack()

calc_button = tk.Button(text="計算 (小数第3位以降は四捨五入されます)", command=calc_length)
calc_button.pack()

root.mainloop()