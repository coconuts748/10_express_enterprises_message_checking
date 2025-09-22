import tkinter as tk
from tkinter import ttk,messagebox

from 已完成.物流信息查询工具.self_mode_deatils import self_mode_use_proxy_details,self_mode_not_use_proxy_details
from 已完成.物流信息查询工具.auto_mode_detaills import inner_auto_mode_use_proxy_details,inner_auto_mode_not_use_proxy_details

def choose_self_or_auto_page():
    def self_mode():
        choose_self_or_auto_page_root.destroy()

        def inner_self_mode_use_proxy():
            self_mode_use_proxy_details()

        def inner_self_mode_not_use_proxy():
            self_mode_not_use_proxy_details()

        def quit_the_choose_self_page():
            if messagebox.askyesno('提示','确认退出?'):
                choose_self_or_auto_page_root.destroy()


        inner_self_mode_root = tk.Tk()
        inner_self_mode_root.title('模式选择界面二')

        inner_self_mode_button = ttk.Button(inner_self_mode_root, text='使用代理', command=inner_self_mode_use_proxy)
        inner_self_mode_button.pack()

        inner_self_mode_button_1 = ttk.Button(inner_self_mode_root, text='一般模式',command=inner_self_mode_not_use_proxy)
        inner_self_mode_button_1.pack()

        inner_self_mode_button_2 = ttk.Button(inner_self_mode_root,text='退出',command=quit_the_choose_self_page)
        inner_self_mode_button_2.pack()

        inner_self_mode_root.mainloop()


    def auto_mode():
        choose_self_or_auto_page_root.destroy()

        def inner_auto_mode_use_proxy():
            inner_auto_mode_use_proxy_details()

        def inner_auto_mode_not_use_proxy():
            inner_auto_mode_not_use_proxy_details()

        def quit_the_choose_auto_page():
            if messagebox.askyesno('提示','确认退出?'):
                auto_mode_root.destroy()

        auto_mode_root = tk.Tk()
        auto_mode_root.title('模式选择界面二')

        auto_mode_button = ttk.Button(auto_mode_root,text='使用代理',command=inner_auto_mode_use_proxy)
        auto_mode_button.pack()

        auto_mode_button_1 = ttk.Button(auto_mode_root,text='一般模式',command=inner_auto_mode_not_use_proxy)
        auto_mode_button_1.pack()

        auto_mode_button_2 = ttk.Button(auto_mode_root,text='退出',command=quit_the_choose_auto_page)
        auto_mode_button_2.pack()

        auto_mode_root.mainloop()

    def quit_choose_self_or_auto_page():
        if messagebox.askyesno('提示','确认退出?'):
            choose_self_or_auto_page_root.destroy()

    choose_self_or_auto_page_root = tk.Tk()
    choose_self_or_auto_page_root.title('模式选择界面一')

    tk.Label(choose_self_or_auto_page_root,text='如知道快递种类可选择以下').pack()
    choose_self_or_auto_page_button = ttk.Button(choose_self_or_auto_page_root,text='自主选择',command=self_mode)
    choose_self_or_auto_page_button.pack()

    tk.Label(choose_self_or_auto_page_root,text='不清楚可选择以下').pack()
    choose_self_or_auto_page_button_1 = ttk.Button(choose_self_or_auto_page_root,text='自动搜索',command=auto_mode)
    choose_self_or_auto_page_button_1.pack()

    choose_self_or_auto_page_button_2 = ttk.Button(choose_self_or_auto_page_root,text='退出',command=quit_choose_self_or_auto_page)
    choose_self_or_auto_page_button_2.pack()

# choose_self_or_auto_page()
