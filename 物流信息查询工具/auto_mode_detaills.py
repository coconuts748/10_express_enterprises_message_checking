import tkinter as tk
from tkinter import ttk,messagebox

from 已完成.物流信息查询工具.all_possible_nets_cotent import zto_express, sto_express, yun_da_express, jt_express, \
    sf_express, y_z_express, zjs_express, yto_express, bai_shi_express, tian_tian_express
from 已完成.物流信息查询工具.default_ip_pool import creat_default_ip_pool

def inner_auto_mode_use_proxy_details():

    def inner_auto_mode_use_proxy_details_():
        def auto_next_page():
            auto_mode_use_proxy_details_root.destroy()
            ip_pool_source_url = str(ip_pool_source_url_.get().strip())
            if ip_pool_source_url is None:
                messagebox.showwarning('Fatal Error','输入无效!')
                pass
            else:
                if messagebox.askyesno('提示',f'输入的链接为{ip_pool_source_url}\n是否继续?'):
                    creat_default_ip_pool(ip_pool_source_url)
                    if messagebox.askyesno('提示','代理池已准备就绪,是否进行下一步?'):

                        #################all_category_here###########
                        def auto_next_page_1():
                            def inner_auto_next_page_1():
                                auto_next_page_check_number = str(auto_next_page_check_number_.get().strip())
                                if auto_next_page_check_number is None:
                                    messagebox.showwarning('提示','输入无效!')
                                else:
                                    try:
                                        try:
                                            zto_express(zto_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            sto_express(zto_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            yun_da_express(zto_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            jt_express(zto_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            sf_express(sf_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            y_z_express(y_z_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            zjs_express(zjs_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            yto_express(yto_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            bai_shi_express(bai_shi_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                        try:
                                            tian_tian_express(tian_tian_express_choose_mode='use_proxy',total_check_number=auto_next_page_check_number)
                                        except Exception :
                                            pass
                                    except Exception as e:
                                        print(f'自动检索物流功能有误:{e}')

                            def quit_inner_auto_next_page_1_page():
                                if messagebox.askyesno('提示','是否确认退出当前页面?'):
                                    auto_next_page_1_root.destroy()

                            auto_next_page_1_root = tk.Tk()
                            auto_next_page_1_root.title()

                            tk.Label(auto_next_page_1_root,text='物流号码:').grid(row=1,column=0,columnspan=2)
                            auto_next_page_check_number_ = tk.Entry(auto_next_page_1_root)
                            auto_next_page_check_number_.insert(0,'删除此内容以输入')
                            auto_next_page_check_number_.grid(row=1,column=3,columnspan=5)

                            auto_next_page_1_button = ttk.Button(auto_next_page_1_root,text='开始检索',command=inner_auto_next_page_1)
                            auto_next_page_1_button.grid(row=2,column=1,columnspan=2)

                            auto_next_page_1_button_1 = ttk.Button(auto_next_page_1_root,text='退出',command=quit_inner_auto_next_page_1_page)
                            auto_next_page_1_button_1.grid(row=2,column=4,columnspan=2)

                            auto_next_page_1_root.mainloop()
                        #################all_category_here###########
                        #####test#########
                        auto_next_page_1()######可测试....
                        #####test#########
        auto_next_page_root = tk.Tk()
        auto_next_page_root.title('ip提取页面')

        ttk.Label(auto_next_page_root,text='代理池来源:').grid(row=2,column=0)
        ip_pool_source_url_ = tk.Entry(auto_next_page_root)
        ip_pool_source_url_.insert(0,'删除此内容以输入')
        ip_pool_source_url_.grid(row=2,column=1,columnspan=5)

        auto_next_page_button = ttk.Button(auto_next_page_root,text='完成',command=auto_next_page)
        auto_next_page_button.grid(row=3,column=1,columnspan=2)

        auto_next_page_root.mainloop()

    def quit_auto_mode_use_proxy_details_page():
        if messagebox.askyesno('提示','确认退出?'):
            auto_mode_use_proxy_details_root.destroy()

    auto_mode_use_proxy_details_root = tk.Tk()
    auto_mode_use_proxy_details_root.title('自动模式(代理)')

    auto_mode_use_proxy_details_button = ttk.Button(auto_mode_use_proxy_details_root,text='退出',command=quit_auto_mode_use_proxy_details_page)
    auto_mode_use_proxy_details_button.pack()

    auto_mode_use_proxy_details_button_1 = ttk.Button(auto_mode_use_proxy_details_root,text='进入提取页面',command=inner_auto_mode_use_proxy_details_)
    auto_mode_use_proxy_details_button_1.pack()

    auto_mode_use_proxy_details_root.mainloop()


def inner_auto_mode_not_use_proxy_details():
    def inner_auto_mode_not_use_proxy_details_():
        auto_mode_not_use_proxy_check_number = str(auto_mode_not_use_proxy_check_number_.get().strip())
        if auto_mode_not_use_proxy_check_number is None:
            messagebox.showwarning('提示','输入无效!')
        else:
            try:
                try:
                    zto_express(zto_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    sto_express(zto_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    yun_da_express(zto_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    jt_express(zto_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    sf_express(sf_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    y_z_express(y_z_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    zjs_express(zjs_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    yto_express(yto_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    bai_shi_express(bai_shi_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
                try:
                    tian_tian_express(tian_tian_express_choose_mode='not_use_proxy',total_check_number=auto_mode_not_use_proxy_check_number)
                except Exception :
                    pass
            except Exception as e:
                print(f'自动检索物流功能有误:{e}')

    def quit_inner_auto_mode_not_use_proxy_details_page_():
        if messagebox.askyesno('提示','是否退出当前页面?'):
            inner_auto_mode_not_use_proxy_details_root.destroy()

    inner_auto_mode_not_use_proxy_details_root = tk.Tk()
    inner_auto_mode_not_use_proxy_details_root.title('自动模式(无代理)')

    tk.Label(inner_auto_mode_not_use_proxy_details_root,text='物流号码:').grid(row=1,column=0,columnspan=2)
    auto_mode_not_use_proxy_check_number_ = tk.Entry(inner_auto_mode_not_use_proxy_details_root)
    auto_mode_not_use_proxy_check_number_.insert(0,'删除此内容以输入')
    auto_mode_not_use_proxy_check_number_.grid(row=1,column=3,columnspan=5)

    inner_auto_mode_not_use_proxy_details_button = ttk.Button(inner_auto_mode_not_use_proxy_details_root,text='点击检索',command=inner_auto_mode_not_use_proxy_details_)
    inner_auto_mode_not_use_proxy_details_button.grid(row=2,column=1,columnspan=2)

    inner_auto_mode_not_use_proxy_details_button_1 = ttk.Button(inner_auto_mode_not_use_proxy_details_root,text='退出',command=quit_inner_auto_mode_not_use_proxy_details_page_)
    inner_auto_mode_not_use_proxy_details_button_1.grid(row=2,column=4,columnspan=2)
    inner_auto_mode_not_use_proxy_details_root.mainloop()

