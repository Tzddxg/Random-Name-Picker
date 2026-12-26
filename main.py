from tkinter import Tk, Label, Button, messagebox, Entry, Checkbutton #引入tkinter组件
import tkinter, random, time, json #引入各个库

#初始化窗口
root = Tk()
root.geometry('1165x620')
root.title("随机点名器")
root.resizable(1, 0)

#初始化变量
with open('./student_data.json','r',encoding='utf-8')as f:
    stu_dct = json.loads(f.read()) #用于储存所有学生信息的字典
stu_random_lst = [] #点名学生列表
delete = tkinter.IntVar() #判断自动删除已点学生用的变量
status_random = 0 #是否正在随机
num = 1 #点名人数

#更新学生列表函数，在下面的add_student()和delete_student()有用到
def update_lst():
    global lst_label, stu_random_lst
    lst_label.destroy()
    lst_label = Label(root, text=f"学生列表：{' '.join(stu_random_lst)}", font=("微软雅黑", 30, "bold"))
    lst_label.place(x=20, y=200)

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
    global stu_dct, stu_random_lst
    stu_random_lst = []
    update_lst()

#更新点名人数的函数，在下面的up_ran_num()和down_ran_num()有用到
def update_ran_num():
    global ran_num_label, num
    ran_num_label.destroy()
    ran_num_label = Label(root, text=f"{num}", font=("微软雅黑", 30, "bold"))
    ran_num_label.place(x=270, y=300)

#增加点名人数的函数
def up_ran_num():
    global num, stu_random_lst
    if num <= len(stu_random_lst):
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
    global status_random, random_label, stu_random_lst, num, out
    while status_random:
        random_label.destroy()
        lst = stu_random_lst[:]
        out = ''
        for i in range(num):
            out += lst.pop(random.randint(0,len(lst))-1) + ' '
        out = out[:-1]
        random_label = Label(root, text=f"抽中列表：{out}", font=("微软雅黑", 30, "bold"))
        random_label.place(x=20, y=400)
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

Label(root, text="随机点名器", font=("微软雅黑", 40, "bold")).place(x=20, y=10) #第一行组件：标题

#第二行组件：修改学生列表
Label(root, text="输入学号：", font=("微软雅黑", 30, "bold")).place(x=20, y=100)
number_text = Entry(root, width=4, font=("微软雅黑", 30, "bold"))
number_text.place(x=220, y=105)
Button(root, text="添加", font=("微软雅黑", 20, "bold"),command=add_student).place(x=350,y=100)
Button(root, text="删除", font=("微软雅黑", 20, "bold"),command=delete_student).place(x=450,y=100)
Button(root, text="全选", font=("微软雅黑", 20, "bold"),command=all_student).place(x=550,y=100)
Button(root, text="重置", font=("微软雅黑", 20, "bold"),command=reset_student).place(x=650,y=100)
Checkbutton(root, text="自动删除被点名学生",font=("微软雅黑", 30, "bold") ,variable=delete).place(x=750,y=95)

#第三行组件：学生列表
lst_label = Label(root, text=f"学生列表：", font=("微软雅黑", 30, "bold"))
lst_label.place(x=20, y=200)

#第四行组件：修改点名人数
Label(root, text="点名人数：", font=("微软雅黑", 30, "bold")).place(x=20, y=300)
Button(root, text="-", font=("微软雅黑", 20, "bold"),command=down_ran_num).place(x=220,y=300)
ran_num_label = Label(root, text=f"{num}", font=("微软雅黑", 30, "bold"))
ran_num_label.place(x=270,y=300)
Button(root, text="+", font=("微软雅黑", 20, "bold"),command=up_ran_num).place(x=330,y=300)

#第五行组件：展示被抽中学生列表
random_label = Label(root, text=f"抽中列表：", font=("微软雅黑", 30, "bold"))
random_label.place(x=20, y=400)

#第六行组件：开始/停止点名
Button(root, text="开始点名", font=("微软雅黑", 30, "bold"),command=start_random).place(x=20,y=500)
Button(root, text="停止点名", font=("微软雅黑", 30, "bold"),command=stop_random).place(x=250,y=500)

#显示主(root)窗口
root.mainloop()