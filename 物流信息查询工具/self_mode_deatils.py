import requests
import tkinter as tk
from tkinter import ttk,messagebox
import sys
from 已完成.物流信息查询工具.default_ip_pool import creat_default_ip_pool
from 已完成.物流信息查询工具.all_possible_nets_cotent import zto_express,sto_express,yun_da_express,jt_express,sf_express,y_z_express,zjs_express,yto_express,bai_shi_express,tian_tian_express



def self_mode_use_proxy_details():
    def inner_self_mode_use_proxy_details():
        ip_pool_url_source = str(ip_pool_url_source__.get().strip())
        if ip_pool_url_source is None:
            messagebox.showwarning('Fatal Error','输入无效!')
        else:
            creat_default_ip_pool(ip_pool_url_source)
            def self_input_check_express_page():
                def inner_self_input_check_express_page():
                    the_check_express_name = str(the_check_express_name_.get().strip())
                    the_check_express_number = str(the_check_express_number_.get().strip())
                    if the_check_express_name is None or the_check_express_number is None:
                        messagebox.showwarning('Fatal Error','输入无效!')
                    else:
                        if messagebox.askyesno('提示',f'你当前查询的物流为:\n{the_check_express_name}\n是否继续?'):
                            if the_check_express_name == '中通':
                                zto_express(zto_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name == '申通':
                                sto_express(zto_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name == '韵达':
                                yun_da_express(zto_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name == '极兔':
                                jt_express(zto_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name =='顺丰':
                                sf_express(sf_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name == '邮政':
                                y_z_express(y_z_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name == '宅急送':
                                zjs_express(zjs_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name == '圆通':
                                yto_express(yto_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name == '百世':
                                bai_shi_express(bai_shi_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            elif the_check_express_name == '天天':
                                tian_tian_express(tian_tian_express_choose_mode='use_proxy',total_check_number=the_check_express_number)
                            else:
                                messagebox.showwarning('提示','物流种类输入无效!')
                                pass

                def quit_inner_self_input_check_express_page():
                    if messagebox.askyesno('提示','确认退出?'):
                        self_input_check_express_page_root.destroy()

                self_input_check_express_page_root = tk.Tk()
                self_input_check_express_page_root.title('选择物流种类界面')

                tk.Label(self_input_check_express_page_root,text='物流名称:').grid(row=1,column=1,columnspan=2)
                the_check_express_name_ = tk.Entry(self_input_check_express_page_root)
                the_check_express_name_.insert(0,'删除此内容以输入')
                the_check_express_name_.grid(row=1,column=3,columnspan=5)

                tk.Label(self_input_check_express_page_root,text='快递单号:').grid(row=2,column=1,columnspan=2)
                the_check_express_number_ = tk.Entry(self_input_check_express_page_root)
                the_check_express_number_.insert(0,'删除此内容以输入')
                the_check_express_number_.grid(row=2,column=3,columnspan=5)

                self_input_check_express_page_button = ttk.Button(self_input_check_express_page_root,text='查询',command=inner_self_input_check_express_page)
                self_input_check_express_page_button.grid(row=3,column=1,columnspan=1)

                self_input_check_express_page_button_1 = ttk.Button(self_input_check_express_page_root,text='退出',command=quit_inner_self_input_check_express_page)
                self_input_check_express_page_button_1.grid(row=3,column=3,columnspan=1)

                self_input_check_express_page_root.mainloop()

            ######输入查询############
            self_input_check_express_page()   #可测试.....
            ######输入查询############

    def quit_self_mode_use_proxy_details_page():
        if messagebox.askyesno('提示','确认退出?'):
            self_mode_use_proxy_details_root.destroy()

    self_mode_use_proxy_details_root = tk.Tk()
    self_mode_use_proxy_details_root.title('自主代理池模式')

    tk.Label(self_mode_use_proxy_details_root,text='代理池来源:').grid(row=1,column=1)
    ip_pool_url_source__ = tk.Entry(self_mode_use_proxy_details_root)
    ip_pool_url_source__.insert(0, '删除此内容以输入')
    ip_pool_url_source__.grid(row=1,column=2,columnspan=5)

    self_mode_use_proxy_details_button = ttk.Button(self_mode_use_proxy_details_root,text='进入提取页面',command=inner_self_mode_use_proxy_details)
    self_mode_use_proxy_details_button.grid(row=2,column=1,columnspan=2)

    self_mode_use_proxy_details_button_1 = ttk.Button(self_mode_use_proxy_details_root,text='退出',command=quit_self_mode_use_proxy_details_page)
    self_mode_use_proxy_details_button_1.grid(row=2,column=4,columnspan=2)

    self_mode_use_proxy_details_root.mainloop()


def self_mode_not_use_proxy_details():
    def inner_self_mode_not_use_proxy_details():
        self_not_use_proxy_express_name = str(self_not_use_proxy_express_name_.get().strip())
        self_not_use_proxy_express_check_number = str(self_not_use_proxy_express_check_number_.get().strip())

        if self_not_use_proxy_express_name is None or self_not_use_proxy_express_check_number is None:
            messagebox.showwarning('提示','输入无效')

        else:
            if self_not_use_proxy_express_name =='中通':
                zto_express(zto_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name == '申通':
                sto_express(zto_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name =='韵达':
                yun_da_express(zto_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name =='极兔':
                jt_express(zto_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name =='顺丰':
                sf_express(sf_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name == '邮政':
                y_z_express(y_z_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name == '宅急送':
                zjs_express(zjs_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name =='圆通':
                yto_express(yto_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name =='百世':
                bai_shi_express(bai_shi_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            elif self_not_use_proxy_express_name =='天天':
                tian_tian_express(tian_tian_express_choose_mode='not_use_proxy',total_check_number=self_not_use_proxy_express_check_number)
            else:
                messagebox.showwarning('提示','物流种类输入无效!')
                pass
    def quit_inner_self_mode_not_use_proxy_details_page():
        if messagebox.askyesno('提示','确认退出当前界面?'):
            sys.exit()


    self_mode_not_use_proxy_details_root = tk.Tk()
    self_mode_not_use_proxy_details_root.title('自主一般模式')

    tk.Label(self_mode_not_use_proxy_details_root,text='物流名称:').grid(row=1,column=1,columnspan=2)
    self_not_use_proxy_express_name_ = tk.Entry(self_mode_not_use_proxy_details_root)
    self_not_use_proxy_express_name_.insert(0,'删除此内容以输入')
    self_not_use_proxy_express_name_.grid(row=1,column=3,columnspan=5)

    tk.Label(self_mode_not_use_proxy_details_root,text='查询号码:').grid(row=2,column=1,columnspan=2)
    self_not_use_proxy_express_check_number_ = tk.Entry(self_mode_not_use_proxy_details_root)
    self_not_use_proxy_express_check_number_.insert(0,'删除此内容以输入')
    self_not_use_proxy_express_check_number_.grid(row=2,column=3,columnspan=5)

    self_mode_not_use_proxy_details_button = ttk.Button(self_mode_not_use_proxy_details_root,text='点击查看',command=inner_self_mode_not_use_proxy_details)
    self_mode_not_use_proxy_details_button.grid(row=3,column=1,columnspan=2)

    self_mode_not_use_proxy_details_button_1 = ttk.Button(self_mode_not_use_proxy_details_root,text='退出',command=quit_inner_self_mode_not_use_proxy_details_page)
    self_mode_not_use_proxy_details_button_1.grid(row=3,column=4,columnspan=2)

    self_mode_not_use_proxy_details_root.mainloop()
