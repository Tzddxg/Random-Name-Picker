from tkinter import Tk, Label, Button, messagebox, Entry, Checkbutton, Frame, Text, Scrollbar #引入tkinter组件
import tkinter, random, time, json, pyglet #引入各个库
from fontTools.ttLib import TTFont

#初始化窗口
root = Tk()
root.geometry('1165x620')
root.minsize(1165, 560)
root.title("随机点名器")
root.resizable(True, True)
root.grid_columnconfigure(0, weight=1)
root.grid_rowconfigure(2, weight=1)
root.grid_rowconfigure(4, weight=1)

#初始化变量
with open('./config.json','r',encoding='utf-8')as f:
    cfg = json.loads(f.read())
font_config = cfg["custom_font"]
stu_dct = cfg["student_data"] #用于储存所有学生信息的字典
stu_random_lst = list(stu_dct.values()) #点名学生列表
delete = tkinter.IntVar() #判断自动删除已点学生用的变量
status_random = 0 #是否正在随机
num = 1 #点名人数

def get_font_family_name(font_path: str) -> str:
    """读取字体文件中的家族名（Tkinter/pyglet 需要的名字）"""
    tt = TTFont(font_path)
    name_table = tt['name']
    # nameID=1 是 Font Family，优先英文（langID 0x409），再回退其他
    fallback = None
    for record in name_table.names:
        if record.nameID == 1:
            if record.langID == 0x409:          # 英文
                return record.toUnicode()
            if fallback is None:
                fallback = record.toUnicode()
    return fallback or name_table.getDebugName(1)

if font_config["enable"]:
    font_path = font_config["path"]
    pyglet.font.add_file(font_path)  # 临时注册字体

    # 获取字体的真实家族名称（假设文件名与内部名有差异）
    font = get_font_family_name(font_path)
else:
    font = "微软雅黑"

#更新学生列表函数，在下面的add_student()和delete_student()有用到
def update_lst():
    update_text(student_list_text, f"学生列表：{' '.join(stu_random_lst)}")

#添加学生函数
def add_student():
    global stu_dct, stu_random_lst
    number = number_text.get()
    if number != '':
        if number in stu_dct.keys():
            if not stu_dct[number] in stu_random_lst:
                stu_random_lst.append(stu_dct[number])
        else:
            messagebox.showerror("随机点名器","学号不存在")
    update_lst()

#删除学生函数
def delete_student():
    global stu_dct, stu_random_lst
    number = number_text.get()
    if number != '' and stu_dct[number] in stu_random_lst:
        stu_random_lst.remove(stu_dct[number])
    update_lst()

#全选学生函数
def all_student():
    global stu_dct, stu_random_lst
    stu_random_lst = list(stu_dct.values())
    update_lst()

#重置学生函数
def reset_student():
    global stu_random_lst
    stu_random_lst = []
    update_lst()

#更新点名人数的函数，在下面的up_ran_num()和down_ran_num()有用到
def update_ran_num():
    ran_num_label.config(text=f"{num}")

#增加点名人数的函数
def up_ran_num():
    global num, stu_random_lst
    if num < len(stu_random_lst):
        num += 1
        update_ran_num()

#减少点名人数的函数
def down_ran_num():
    global num
    if num >= 2:
        num -= 1
        update_ran_num()

#实现status=1时一直随机的功能，直到按下停止随机(status=0)
def random_student():
    global status_random, stu_random_lst, num, out
    while status_random:
        lst = stu_random_lst[:]
        out = ''
        for i in range(num):
            out += lst.pop(random.randint(0,len(lst))-1) + ' '
        out = out[:-1]
        update_text(random_list_text, f"抽中列表：{out}")
        time.sleep(0.03)
        root.update() #这行绝对不能删

#开始随机
def start_random():
    global status_random, stu_random_lst, num
    if len(stu_random_lst) > 0:
        if num <= len(stu_random_lst):
            status_random = 1
        else:
            messagebox.showerror("随机点名器","点名人数不可大于学生列表人数")
    else:
        messagebox.showerror("随机点名器","学生列表不可为空")
    random_student()

#停止随机
def stop_random():
    global status_random, delete, stu_random_lst, out
    status_random = 0
    if delete.get():
        for i in out.split(' '):
            stu_random_lst.remove(i)
        update_lst()

#更新可滚动文本框的内容
def update_text(text_widget, content):
    text_widget.configure(state='normal')
    text_widget.delete('1.0', 'end')
    text_widget.insert('1.0', content)
    text_widget.configure(state='disabled')
    text_widget.yview_moveto(0.0)

#创建带纵向滚动条的列表框，内容过多时可以换行并滚动查看
def create_scrollable_text(row, initial_text):
    frame = Frame(root)
    frame.grid(row=row, column=0, sticky='nsew', padx=20, pady=4)
    frame.grid_rowconfigure(0, weight=1)
    frame.grid_columnconfigure(0, weight=1)

    text_widget = Text(
        frame,
        font=(font, 30, "bold"),
        wrap='word',
        height=1,
        width=1,
        borderwidth=0,
        highlightthickness=0,
        background=root.cget('background'),
        cursor='arrow'
    )
    scrollbar = Scrollbar(frame, orient='vertical', command=text_widget.yview)
    text_widget.configure(yscrollcommand=scrollbar.set)

    def on_mousewheel(event):
        text_widget.yview_scroll(int(-event.delta / 120), 'units')

    text_widget.bind('<MouseWheel>', on_mousewheel)
    text_widget.grid(row=0, column=0, sticky='nsew')
    scrollbar.grid(row=0, column=1, sticky='ns', padx=(6, 0))
    update_text(text_widget, initial_text)
    return text_widget

Label(root, text="随机点名器", font=(font, 40, "bold")).grid(row=0, column=0, sticky='w', padx=20, pady=(10, 0)) #第一行组件：标题

#第二行组件：修改学生列表
input_frame = Frame(root)
input_frame.grid(row=1, column=0, sticky='ew', padx=20, pady=(10, 0))
Label(input_frame, text="输入学号：", font=(font, 30, "bold")).pack(side='left')
number_text = Entry(input_frame, width=4, font=(font, 30, "bold"))
number_text.pack(side='left', padx=(10, 20))
Button(input_frame, text="添加", font=(font, 20, "bold"),command=add_student).pack(side='left', padx=(0, 8))
Button(input_frame, text="删除", font=(font, 20, "bold"),command=delete_student).pack(side='left', padx=(0, 8))
Button(input_frame, text="全选", font=(font, 20, "bold"),command=all_student).pack(side='left', padx=(0, 8))
Button(input_frame, text="重置", font=(font, 20, "bold"),command=reset_student).pack(side='left', padx=(0, 8))
Checkbutton(input_frame, text="自动删除被点名学生",font=(font, 30, "bold") ,variable=delete).pack(side='left', padx=(10, 0))

#第三行组件：学生列表（可换行、可滚动）
student_list_text = create_scrollable_text(2, f"学生列表：{' '.join(stu_random_lst)}")

#第四行组件：修改点名人数
num_frame = Frame(root)
num_frame.grid(row=3, column=0, sticky='w', padx=20)
Label(num_frame, text="点名人数：", font=(font, 30, "bold")).pack(side='left')
Button(num_frame, text="-", font=(font, 20, "bold"),command=down_ran_num).pack(side='left', padx=(20, 10))
ran_num_label = Label(num_frame, text=f"{num}", font=(font, 30, "bold"))
ran_num_label.pack(side='left', padx=(0, 10))
Button(num_frame, text="+", font=(font, 20, "bold"),command=up_ran_num).pack(side='left')

#第五行组件：展示被抽中学生列表（可换行、可滚动）
random_list_text = create_scrollable_text(4, "抽中列表：")

#第六行组件：开始/停止点名
button_frame = Frame(root)
button_frame.grid(row=5, column=0, sticky='w', padx=20, pady=(8, 12))
Button(button_frame, text="开始点名", font=(font, 30, "bold"),command=start_random).pack(side='left', padx=(0, 30))
Button(button_frame, text="停止点名", font=(font, 30, "bold"),command=stop_random).pack(side='left')

#显示主(root)窗口
root.mainloop()
