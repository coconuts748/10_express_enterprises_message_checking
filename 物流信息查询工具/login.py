import tkinter
from tkinter import messagebox,ttk
import sys
import time
from 已完成.物流信息查询工具.parts_to_cite import creat_txt,creat_json,encrypt_content,cite_search_start_no_sand_box
from 已完成.物流信息查询工具.choose_self_or_auto_and_whether_use_ip_pool import choose_self_or_auto_page


class UserData:
    def __init__(self):
        self.dic = {}

    def enhance_data(self,data_name,data_code):
        try:
            if data_name is None or data_code is None:
                return
            elif len(data_name) == 0 or len(data_code) == 0:
                return
            else:
                data_name_ = encrypt_content(data_name)
                data_code_ = encrypt_content(data_code)
                self.dic[data_name_] = data_code_

                try:
                    creat_json(json_name='transport_user_data.json', json_content=self.dic, write_mode='wb')
                except Exception as e:
                    print(f'账户信息写入失败:{e}')

        except Exception as e:
            print(f'添加失败:{e}')

    def delete_data(self, data_name):
        try:
            if data_name is None:
                return
            elif len(data_name) == 0 or data_name not in self.dic:
                return
            else:
                data_name_ = encrypt_content(data_name)
                del self.dic[data_name_]
                try:
                    creat_json(json_name='transport_user_data.json', json_content=self.dic, write_mode='wb')
                except Exception as e:
                    print(f'账户信息删除失败:{e}')
        except Exception as e:
            print(f'删除失败:{e}')

transport_user_data = UserData()
transport_user_data.enhance_data(data_name='name',data_code='code')
# print(transport_user_data.dic)


def login_modes_combine_page():
    def login_modes_progress_page(progress_title, function_describe, refresh_time):
        def inner_login_modes_progress_page():
            login_modes_progress_page_progress['value'] = 0
            max_value_here = 100
            login_modes_progress_page_progress['maximum'] = max_value_here
            for i in range(0, max_value_here + 1):
                login_modes_progress_page_progress['value'] = i
                login_modes_combine_page_root.update_idletasks()
                time.sleep(refresh_time)

        login_modes_progress_page__root = tkinter.Tk()
        login_modes_progress_page__root.title(progress_title)

        login_modes_progress_page_progress = ttk.Progressbar(login_modes_progress_page__root, orient='horizontal',length=200, mode='determinate')
        login_modes_progress_page_progress.pack()

        login_modes_progress_page_button = ttk.Button(login_modes_progress_page__root, text=f'{function_describe}',command=inner_login_modes_progress_page)
        login_modes_progress_page_button.pack()

        login_modes_progress_page__root.mainloop()

    def go_to_login():
        # login_modes_combine_page_root.destroy()
        def inner_go_to_login():
            login_account = str(login_account_.get().strip())
            login_password = str(login_password_.get().strip())
            if login_account is None or login_password is None:
                messagebox.showwarning('Fatal Error', '输入无效!')
                sys.exit()
            else:
                if messagebox.askyesno('提示', '确认登录?'):
                    try:
                        print()
                        login_account__ = encrypt_content(login_account)
                        login_password__ = encrypt_content(login_password)
                        if transport_user_data.dic[login_account__] == login_password__:
                            if messagebox.askyesno(f'登陆成功!欢迎:{login_account}', '是否继续?'):
                                login_modes_combine_page_root.destroy()
                                go_to_login_root.destroy()

                                #######next_spage##############
                                choose_self_or_auto_page()
                                #######next_spage##############
                    except Exception as e:
                        print(f'读取储存信息失败:{e}')

        def quit_login_page():
            if messagebox.askyesno('提示', '是否退出房前界面?'):
                go_to_login_root.quit()

        go_to_login_root = tkinter.Tk()
        go_to_login_root.title('登陆界面')

        tkinter.Label(go_to_login_root, text='账号:').grid(row=2, column=0)
        login_account_ = tkinter.Entry(go_to_login_root)
        login_account_.insert(0, '删除此内容以输入')
        login_account_.grid(row=2, column=1, columnspan=5)

        tkinter.Label(go_to_login_root, text='密码:').grid(row=3, column=0)
        login_password_ = tkinter.Entry(go_to_login_root, show='*')
        login_password_.grid(row=3, column=1, columnspan=5)

        go_to_login_button = ttk.Button(go_to_login_root, text='登录', command=inner_go_to_login)
        go_to_login_button.grid(row=4, column=2, columnspan=1)

        go_to_login_button_1 = ttk.Button(go_to_login_root, text='退出', command=quit_login_page)
        go_to_login_button_1.grid(row=4, column=4, columnspan=1)

        go_to_login_root.mainloop()

    def go_to_registrate():
        # login_modes_combine_page_root.destroy()
        def inner_go_to_registrate():
            registrate_account = str(registrate_account_.get().strip())
            registrate_password = str(registrate_password_.get().strip())
            try:
                if registrate_account is None or registrate_password is None:
                    messagebox.showwarning('Fatal Error','输入信息无效!')
                    sys.exit()
                else:
                    if messagebox.askyesno('提示',f'你输入的信息为:\n{registrate_account}\n{registrate_password}\n是否确认?'):
                        go_to_registrate_root.destroy()
                        try:
                            registrate_account_message = encrypt_content(registrate_account)
                            registrate_password_message = encrypt_content(registrate_password)
                            transport_user_data.enhance_data(data_name=registrate_account_message,data_code=registrate_password_message)
                            #########save_message#################
                            user_new_message = {
                                registrate_account : registrate_password
                            }
                            creat_txt(text_name='registrate_message.txt',text_content=str(user_new_message),text_encode='utf-8',write_mode='w')
                            login_modes_progress_page(progress_title='注册中...',function_describe='开始注册',refresh_time=0.02)
                            #########save_message#################
                            if messagebox.askyesno('账号信息已成功注册!','信息已保存至当前文件夹\n现可进行登录！是否跳转至登录界面?'):

                                ############login_here#################
                                go_to_login()
                                ############login_here#################

                        except Exception as e:
                            print(f'添加字典失败:{e}')

            except Exception as e:
                print(f'注册账号失败:{e}')
        def quit_registrate_page():
            if messagebox.askyesno('提示','是否退出当前界面?'):
                go_to_registrate_root.quit()

        go_to_registrate_root = tkinter.Tk()
        go_to_registrate_root.title('注册界面')

        tkinter.Label(go_to_registrate_root,text='注册账号:').grid(row=2,column=0)
        registrate_account_ = tkinter.Entry(go_to_registrate_root)
        registrate_account_.insert(0,'删除此内容以输入')
        registrate_account_.grid(row=2,column=1,columnspan=5)

        tkinter.Label(go_to_registrate_root,text='注册账号:').grid(row=3,column=0)
        registrate_password_ = tkinter.Entry(go_to_registrate_root,show='*')
        registrate_password_.grid(row=3,column=1,columnspan=5)

        go_to_registrate_button = ttk.Button(go_to_registrate_root,text='完成注册',command=inner_go_to_registrate)
        go_to_registrate_button.grid(row=4,column=2,columnspan=1)

        go_to_registrate_button_1 = ttk.Button(go_to_registrate_root,text='退出',command=quit_registrate_page)
        go_to_registrate_button_1.grid(row=4,column=4,columnspan=1)

        go_to_registrate_root.mainloop()

    def go_for_help():
        login_modes_combine_page_root.destroy()
        go_for_help__ = cite_search_start_no_sand_box()
        go_for_help__.get('https://www.baidu.com/')
        go_for_help__.maximize_window()

    def quit_login_modes_page():
        if messagebox.askyesno('提示','是否确认退出?'):
            login_modes_combine_page_root.destroy()

    login_modes_combine_page_root = tkinter.Tk()
    login_modes_combine_page_root.title('工具首界面')

    login_modes_combine_page_button = ttk.Button(login_modes_combine_page_root,text='去登陆',command=go_to_login)
    login_modes_combine_page_button.pack()

    login_modes_combine_page_button_1 = ttk.Button(login_modes_combine_page_root,text='去注册',command=go_to_registrate)
    login_modes_combine_page_button_1.pack()

    login_modes_combine_page_button_2 = ttk.Button(login_modes_combine_page_root,text='退出',command=quit_login_modes_page)
    login_modes_combine_page_button_2.pack()

    login_modes_combine_page_button_3 = ttk.Button(login_modes_combine_page_root,text='帮助',command=go_for_help)
    login_modes_combine_page_button_3.pack()

    login_modes_combine_page_root.mainloop()

login_modes_combine_page()