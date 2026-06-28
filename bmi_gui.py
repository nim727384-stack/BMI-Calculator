import tkinter as tk
from tkinter import messagebox


def calculate_bmi():
    try:
        # 获取输入框中的数据
        weight = float(entry_weight.get())
        height_cm = float(entry_height.get())

        # 你的 BMI 计算逻辑
        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        if bmi < 18.5:
            status = "身材分类：偏瘦 🦴，要多吃点营养哦！"
        elif bmi < 24:
            status = "身材分类：正常 ✅，太棒了，继续保持！"
        elif bmi < 28:
            status = "身材分类：偏胖 📈，注意管住嘴、迈开腿哈。"
        else:
            status = "身材分类：肥胖 ⚠️，为了健康，要开始科学减肥啦！"

        # 在界面上显示结果
        label_result.config(text=f"BMI 指数: {bmi:.2f}\n身材分类: {status}")
    except ValueError:
        messagebox.showerror("错误", "请输入有效的身高和体重数字！")


# 1. 创建主窗口
root = tk.Tk()
root.title("BMI 体质计算器")
root.geometry("300x250")

# 2. 创建界面组件
tk.Label(root, text="体重 (kg):").pack(pady=5)
entry_weight = tk.Entry(root)
entry_weight.pack()

tk.Label(root, text="身高 (cm):").pack(pady=5)
entry_height = tk.Entry(root)
entry_height.pack()

# 3. 绑定计算按钮
btn_calc = tk.Button(root, text="开始计算", command=calculate_bmi)
btn_calc.pack(pady=15)

# 4. 结果显示标签
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"))
label_result.pack(pady=10)

# 启动窗口主循环
root.mainloop()