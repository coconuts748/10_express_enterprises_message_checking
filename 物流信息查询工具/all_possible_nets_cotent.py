from 已完成.物流信息查询工具.parts_to_cite import cite_search_start_contain_proxy,cite_search_start_no_sand_box
import requests
from selenium.webdriver.common.by import By
import time
import pytesseract
from PIL import Image
from 已完成.物流信息查询工具.default_ip_pool import  been_versify_ip_pool
import random



def zto_express(zto_choose_mode,total_check_number):
    ato_express_check_url = 'https://www.ickd.cn/zhongtong.html'
    zto_express_check_input_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[1]/input'
    zto_express_ensure_check_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[2]/input'

    def zto_express_without_proxy(zto_check_number):
        zto_launch = cite_search_start_no_sand_box()
        try:

            zto_launch.get(ato_express_check_url)
            zto_launch.minimize_window()
            try:
                zto_launch.implicitly_wait(120)
                zto_launch.find_element(By.XPATH, zto_express_check_input_location).click()
                zto_launch.find_element(By.XPATH, zto_express_check_input_location).send_keys(zto_check_number)
                if zto_check_number is None:
                    pass
                else:
                    zto_launch.find_element(By.XPATH, zto_express_ensure_check_location).click()
                    zto_launch.implicitly_wait(120)
                    zto_launch.get_screenshot_as_file('zto_express_message_without_proxy.png')
                    time.sleep(2)
                    zto_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')

    def zto_express_use_proxy(zto_check_number, zto_ip_instead):
        zto_launch = cite_search_start_contain_proxy(zto_ip_instead)
        try:
            zto_launch.get(ato_express_check_url)
            zto_launch.minimize_window()
            zto_launch.implicitly_wait(120)
            try:
                zto_launch.find_element(By.XPATH, zto_express_check_input_location).click()
                zto_launch.find_element(By.XPATH, zto_express_check_input_location).send_keys(zto_check_number)
                if zto_check_number is None:
                    pass
                else:
                    zto_launch.find_element(By.XPATH, zto_express_ensure_check_location).click()
                    zto_launch.implicitly_wait(120)
                    zto_launch.get_screenshot_as_file('zto_express_message_use_prosy.png')
                    time.sleep(2)
                    zto_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')

    if zto_choose_mode == 'not_use_proxy':
        zto_express_without_proxy(zto_check_number=total_check_number)

    elif zto_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                zto_ip_instead_ = random.choice(been_versify_ip_pool)
                zto_express_use_proxy(zto_check_number=total_check_number, zto_ip_instead=zto_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')

    else:
        pass

####################zto_express_message####################

def sto_express(zto_choose_mode,total_check_number):
    sto_express_check_url = 'https://www.ickd.cn/shentong.html'
    sto_express_check_input_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[1]/input'
    sto_express_ensure_check_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[2]/input'

    def sto_express_without_proxy(sto_check_number):
        sto_launch = cite_search_start_no_sand_box()

        try:
            sto_launch.get(sto_express_check_url)
            sto_launch.minimize_window()
            sto_launch.implicitly_wait(120)
            try:
                sto_launch.find_element(By.XPATH, sto_express_check_input_location).click()
                sto_launch.find_element(By.XPATH, sto_express_check_input_location).send_keys(sto_check_number)
                if sto_check_number is None:
                    pass
                else:
                    sto_launch.find_element(By.XPATH, sto_express_ensure_check_location).click()
                    sto_launch.implicitly_wait(120)
                    sto_launch.get_screenshot_as_file('sto_express_message_without_proxy.png')
                    time.sleep(2)
                    sto_launch.quit()

            except Exception as e:
                print(f'网站定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')

    def sto_express_use_proxy(sto_check_number, sto_ip_instead):
        sto_launch = cite_search_start_contain_proxy(sto_ip_instead)
        try:
            sto_launch.get(sto_express_check_url)
            sto_launch.minimize_window()
            sto_launch.implicitly_wait(120)
            try:
                sto_launch.find_element(By.XPATH, sto_express_check_input_location).click()
                sto_launch.find_element(By.XPATH, sto_express_check_input_location).send_keys(sto_check_number)
                if sto_check_number is None:
                    pass
                else:
                    sto_launch.find_element(By.XPATH, sto_express_ensure_check_location).click()
                    sto_launch.implicitly_wait(120)
                    sto_launch.get_screenshot_as_file('sto_express_message_use_proxy.png')
                    time.sleep(2)
                    sto_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e :
            print(f'驱动启动失败:{e}')

    if zto_choose_mode == 'not_use_proxy':
        sto_express_without_proxy(sto_check_number=total_check_number)
    elif zto_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                sto_ip_instead_ = random.choice(been_versify_ip_pool)
                sto_express_use_proxy(sto_check_number=total_check_number, sto_ip_instead=sto_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')

    else:
        pass

####################sto_express_message####################

def yun_da_express(zto_choose_mode,total_check_number):
    yun_da_express_check_url = 'https://www.ickd.cn/yunda.html'
    yun_da_express_check_input_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[1]/input'
    yun_da_express_ensure_check_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[2]/input'

    def yun_da_express_without_proxy(zto_check_number):
        yun_da_launch = cite_search_start_no_sand_box()
        try:
            yun_da_launch.get(yun_da_express_check_url)
            yun_da_launch.minimize_window()
            yun_da_launch.implicitly_wait(120)
            try:
                yun_da_launch.find_element(By.XPATH, yun_da_express_check_input_location).click()
                yun_da_launch.find_element(By.XPATH, yun_da_express_check_input_location).send_keys(zto_check_number)
                if zto_check_number is None:
                    pass
                else:
                    yun_da_launch.find_element(By.XPATH, yun_da_express_ensure_check_location).click()
                    yun_da_launch.implicitly_wait(120)
                    yun_da_launch.get_screenshot_as_file('yun_da_express_message_without_proxy.png')
                    time.sleep(2)
                    yun_da_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e :
            print(f'驱动启动失败:{e}')

    def yun_da_express_use_proxy(zto_check_number,yun_da_ip_instead):
        yun_da_launch = cite_search_start_contain_proxy(yun_da_ip_instead)
        try:
            yun_da_launch.get(yun_da_express_check_url)
            yun_da_launch.minimize_window()
            yun_da_launch.implicitly_wait(120)
            try:
                yun_da_launch.find_element(By.XPATH, yun_da_express_check_input_location).click()
                yun_da_launch.find_element(By.XPATH, yun_da_express_check_input_location).send_keys(zto_check_number)
                if zto_check_number is None:
                    pass
                else:
                    yun_da_launch.find_element(By.XPATH, yun_da_express_ensure_check_location).click()
                    yun_da_launch.implicitly_wait(120)
                    yun_da_launch.get_screenshot_as_file('yun_da_express_message_use_proxy.png')
            except Exception as e:
                print(f'网页定位失败:{e}')
        except Exception as e :
            print(f'驱动启动失败:{e}')

    if zto_choose_mode == 'not_use_proxy':
        yun_da_express_without_proxy(zto_check_number=total_check_number)
    elif zto_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                yun_da_ip_instead_ = random.choice(been_versify_ip_pool)
                yun_da_express_use_proxy(zto_check_number=total_check_number,yun_da_ip_instead=yun_da_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')
    else:
        pass

####################yun_da_express_message####################

def jt_express(zto_choose_mode,total_check_number):
    jt_express_check_url = 'https://www.jtexpress.cn/'
    jt_express_check_input_location_first = '/html/body/div[1]/div[3]/div/div/div[1]/div/div[1]'
    jt_express_check_input_location_second = '/html/body/div[1]/div[3]/div/div/div[1]/div/div[1]/textarea'
    jt_express_ensure_check_location = '/html/body/div[1]/div[3]/div/div/div[1]/div/div[1]/div[4]'


    def jt_express_without_proxy(j_check_number):
        jt_launch = cite_search_start_no_sand_box()
        try:
            jt_launch.get(jt_express_check_url)
            jt_launch.minimize_window()
            jt_launch.implicitly_wait(120)
            try:
                jt_launch.find_element(By.XPATH, jt_express_check_input_location_first).click()
                jt_launch.find_element(By.XPATH, jt_express_check_input_location_second).send_keys(j_check_number)
                if j_check_number is None:
                    pass
                else:
                    jt_launch.find_element(By.XPATH, jt_express_ensure_check_location).click()
                    jt_launch.implicitly_wait(120)
                    jt_launch.get_screenshot_as_file('jt_express_message_without_proxy.png')
                    time.sleep(2)
                    jt_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')

    def jt_express_use_proxy(jt_check_number,jt_ip_instead):
        jt_launch = cite_search_start_contain_proxy(jt_ip_instead)
        try:
            jt_launch.get(jt_express_check_url)
            jt_launch.minimize_window()
            jt_launch.implicitly_wait(120)
            try:
                jt_launch.find_element(By.XPATH, jt_express_check_input_location_first).click()
                jt_launch.find_element(By.XPATH, jt_express_check_input_location_second).send_keys(jt_check_number)
                jt_launch.find_element(By.XPATH, jt_express_ensure_check_location).click()
                jt_launch.implicitly_wait(120)
                jt_launch.get_screenshot_as_file('jt_express_message_use_proxy.png')
                time.sleep(2)
                jt_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')
    
    if zto_choose_mode == 'not_use_proxy':
        jt_express_without_proxy(j_check_number=total_check_number)
    elif zto_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                jt_ip_instead_ = random.choice(been_versify_ip_pool)
                jt_express_use_proxy(jt_check_number=total_check_number,jt_ip_instead=jt_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')
    else:
        pass

####################jt_express_message####################

def sf_express(sf_choose_mode,total_check_number):
    sf_express_check_url = 'https://www.sf-express.com/chn/sc'
    sf_express_check_input_location = '/html/body/div[1]/div/section/div[3]/div[1]/div'
    sf_express_ensure_check_location = '/html/body/div[1]/div/section/div[3]/div[1]/button'

    def sf_express_without_proxy(sf_check_number):
        sf_launch = cite_search_start_no_sand_box()
        try:
            sf_launch.get(sf_express_check_url)
            sf_launch.minimize_window()
            sf_launch.implicitly_wait(120)
            try:
                sf_launch.find_element(By.XPATH, sf_express_check_input_location).click()
                sf_launch.find_element(By.XPATH, sf_express_ensure_check_location).send_keys(sf_check_number)
                if sf_check_number is None:
                    pass
                else:
                    sf_launch.find_element(By.XPATH, sf_express_ensure_check_location).click()
                    sf_launch.implicitly_wait(120)
                    sf_launch.get_screenshot_as_file('sf_express_message_without_proxy.png')
                    time.sleep(2)
                    sf_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')

    def sf_express_use_proxy(sf_check_number,sf_ip_instead):
        sf_launch = cite_search_start_contain_proxy(sf_ip_instead)
        try:
            sf_launch.get(sf_express_check_url)
            sf_launch.minimize_window()
            sf_launch.implicitly_wait(120)
            try:
                sf_launch.find_element(By.XPATH, sf_express_check_input_location).click()
                sf_launch.find_element(By.XPATH, sf_express_ensure_check_location).send_keys(sf_check_number)
                if sf_check_number is None:
                    pass
                else:
                    sf_launch.find_element(By.XPATH, sf_express_ensure_check_location).click()
                    sf_launch.implicitly_wait(120)
                    sf_launch.get_screenshot_as_file('sf_express_message_use_proxy.png')
                    time.sleep(2)
                    sf_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')

    if sf_choose_mode == 'not_use_proxy':
        sf_express_without_proxy(sf_check_number=total_check_number)
    elif sf_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                sf_ip_instead_ = random.choice(been_versify_ip_pool)
                sf_express_use_proxy(sf_check_number=total_check_number,sf_ip_instead=sf_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')
    else:
        pass

####################sf_express_message####################

def y_z_express(y_z_choose_mode,total_check_number):
    y_z_express_check_url = 'https://www.ickd.cn/pingyou.html'
    y_z_express_check_input_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[1]/input'
    y_z_express_ensure_check_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[2]/input'

    def y_z_express_without_proxy(y_z_check_number):
        y_z_launch = cite_search_start_no_sand_box()
        try:
            y_z_launch.get(y_z_express_check_url)
            y_z_launch.minimize_window()
            y_z_launch.implicitly_wait(120)
            try:
                y_z_launch.find_element(By.XPATH, y_z_express_check_input_location).click()
                y_z_launch.find_element(By.XPATH,y_z_express_check_input_location).send_keys(y_z_check_number)
                if y_z_check_number is None:
                    pass
                else:
                    y_z_launch.find_element(By.XPATH, y_z_express_ensure_check_location).click()
                    y_z_launch.implicitly_wait(120)
                    y_z_launch.get_screenshot_as_file('y_z_express_message_without_proxy.png')
                    time.sleep(2)
                    y_z_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')

    def y_z_express_use_proxy(y_z_check_number,y_z_ip_instead):
        y_z_launch = cite_search_start_contain_proxy(y_z_ip_instead)
        try:
            y_z_launch.get(y_z_express_check_url)
            y_z_launch.minimize_window()
            y_z_launch.implicitly_wait(120)
            try:
                y_z_launch.find_element(By.XPATH,y_z_express_check_input_location).click()
                y_z_launch.find_element(By.XPATH,y_z_express_check_input_location).send_keys(y_z_check_number)
                if y_z_check_number is None:
                    pass
                else:
                    y_z_launch.find_element(By.XPATH, y_z_express_ensure_check_location).click()
                    y_z_launch.implicitly_wait(120)
                    y_z_launch.get_screenshot_as_file('y_z_express_message_use_proxy.png')
                    time.sleep(2)
                    y_z_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')
        except Exception as e:
            print(f'驱动启动失败:{e}')

    if y_z_choose_mode == 'not_use_proxy':
        y_z_express_without_proxy(y_z_check_number=total_check_number)
    elif y_z_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                y_z_ip_instead_ = random.choice(been_versify_ip_pool)
                y_z_express_use_proxy(y_z_check_number=total_check_number,y_z_ip_instead=y_z_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')
    else:
        pass

####################y_z_express_message####################

def zjs_express(zjs_choose_mode,total_check_number):
    zjs_express_check_url = 'https://www.zjs.com.cn/hwcx/index.jhtml'
    zjs_express_check_input_location = '/html/body/div[3]/div[1]/form/div/div[1]/div[1]/textarea'
    zjs_express_ensure_check_location = '/html/body/div[3]/div[1]/form/div/a'

    def zjs_express_without_proxy(zjs_check_number):

        zjs_launch = cite_search_start_no_sand_box()
        try:
            zjs_launch.get(zjs_express_check_url)
            zjs_launch.minimize_window()
            zjs_launch.set_window_size(width=600, height=1000)
            zjs_launch.implicitly_wait(120)
            zjs_launch.get_screenshot_as_file('versify_photo.png')
            try:
                versify_photo = Image.open('versify_photo.png')
                photo_crop_area = (242, 770, 327, 798)
                crop_photo = versify_photo.crop(photo_crop_area)
                crop_photo.save('zjs_versify_photo_.png')
                versify_photo_string = pytesseract.image_to_string('zjs_versify_photo_.png')
                # print(len(versify_photo_string))
                if len(versify_photo_string) == 0:
                    print('验证码识别失败...')
                    pass
                else:
                    try:
                        zjs_launch.find_element(By.XPATH, zjs_express_check_input_location).click()
                        zjs_launch.find_element(By.XPATH, zjs_express_check_input_location).send_keys(
                            zjs_check_number)
                        if versify_photo_string is None:
                            pass
                        else:
                            zjs_launch.find_element(By.XPATH, zjs_express_ensure_check_location).click()
                            zjs_launch.get_screenshot_as_file('zjs_express_without_proxy.png')
                            time.sleep(2)
                            zjs_launch.quit()
                    except Exception as e:
                        print(f'网页定位失败:{e}')

            except Exception as e:
                print(f'验证码裁剪失败:{e}')

        except Exception as e:
            print(f'驱动启动失败{e}')

    def zjs_express_use_proxy(zjs_check_number,zjs_ip_instead):
        zjs_launch = cite_search_start_contain_proxy(zjs_ip_instead)
        try:
            zjs_launch.get(zjs_express_check_url)
            zjs_launch.set_window_size(width=600, height=1000)
            zjs_launch.minimize_window()
            zjs_launch.implicitly_wait(120)
            zjs_launch.get_screenshot_as_file('versify_photo.png')
            try:
                versify_photo = Image.open('versify_photo.png')
                photo_crop_area = (242, 770, 327, 798)
                crop_photo = versify_photo.crop(photo_crop_area)
                crop_photo.save('zjs_versify_photo_.png')
                versify_photo_string = pytesseract.image_to_string('zjs_versify_photo_.png')
                # print(len(versify_photo_string))
                if len(versify_photo_string) == 0:
                    print('验证码识别失败...')
                    pass
                else:
                    try:
                        zjs_launch.find_element(By.XPATH, zjs_express_check_input_location).click()
                        zjs_launch.find_element(By.XPATH, zjs_express_check_input_location).send_keys(
                            zjs_check_number)
                        if versify_photo_string is None:
                            pass
                        else:
                            zjs_launch.find_element(By.XPATH, zjs_express_ensure_check_location).click()
                            zjs_launch.get_screenshot_as_file('zjs_express_without_proxy.png')
                            time.sleep(2)
                            zjs_launch.quit()
                    except Exception as e:
                        print(f'网页定位失败:{e}')
            except Exception as e:
                print(f'图片剪裁失败:{e}')
        except Exception as e:
            print(f'{e}')
    if zjs_choose_mode == 'use_proxy':
        try:
            if zjs_express_use_proxy is None:
                pass
            else:
                zjs_ip_instead_ = random.choice(been_versify_ip_pool)
                zjs_express_use_proxy(zjs_check_number=total_check_number,zjs_ip_instead=zjs_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')
    elif zjs_choose_mode == 'not_use_proxy':
        zjs_express_without_proxy(zjs_check_number=total_check_number)
    else:
        pass

####################zjs_express_message####################

def yto_express(yto_choose_mode,total_check_number):
    yto_express_check_url = 'https://www.ickd.cn/yuantong.html'
    yto_express_check_input_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[1]/input'
    yto_express_ensure_check_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[2]/input'

    def yto_express_without_proxy(yto_check_number):
        yto_launch = cite_search_start_no_sand_box()
        try:
            yto_launch.get(yto_express_check_url)
            yto_launch.minimize_window()
            yto_launch.implicitly_wait(120)
            try:
                yto_launch.find_element(By.XPATH, yto_express_check_input_location).click()
                yto_launch.find_element(By.XPATH, yto_express_ensure_check_location).send_keys(yto_check_number)
                if yto_check_number is None:
                    pass
                else:
                    yto_launch.find_element(By.XPATH, yto_express_ensure_check_location).click()
                    yto_launch.get_screenshot_as_file('yz_express_message_without_proxy.png')
                    time.sleep(2)
                    yto_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')
        except Exception as e:
            print(f'驱动启动失败:{e}')

    def yto_express_use_proxy(yto_check_number,yto_ip_instead):
        yto_launch = cite_search_start_contain_proxy(yto_ip_instead)
        try:
            yto_launch.get(yto_express_check_url)
            yto_launch.minimize_window()
            yto_launch.implicitly_wait(120)
            try:
                yto_launch.find_element(By.XPATH, yto_express_check_input_location).click()
                yto_launch.find_element(By.XPATH, yto_express_ensure_check_location).send_keys(yto_check_number)
                if yto_check_number is None:
                    pass
                else:
                    yto_launch.find_element(By.XPATH, yto_express_ensure_check_location).click()
                    yto_launch.get_screenshot_as_file('yz_express_message_with_proxy.png')
                    time.sleep(2)
                    yto_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')
        except Exception as e:
            print(f'驱动启动失败:{e}')

    if yto_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                yto_ip_instead_ = random.choice(been_versify_ip_pool)
                yto_express_use_proxy(yto_check_number=total_check_number,yto_ip_instead=yto_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')

    elif yto_choose_mode == 'not_use_proxy':
        yto_express_without_proxy(yto_check_number=total_check_number)

####################zjs_express_message####################

def bai_shi_express(bai_shi_choose_mode,total_check_number):
    bai_shi_express_check_url = 'https://www.ickd.cn/huitong.html'
    bai_shi_express_check_input_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[1]/input'
    bai_shi_express_ensure_check_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[2]/input'
    def bai_shi_express_without_proxy(bai_shi_check_number):
        bai_launch = cite_search_start_no_sand_box()
        try:
            bai_launch.get(bai_shi_express_check_url)
            bai_launch.minimize_window()
            bai_launch.implicitly_wait(120)
            try:
                bai_launch.find_element(By.XPATH, bai_shi_express_check_input_location).click()
                bai_launch.find_element(By.XPATH, bai_shi_express_check_input_location).send_keys(bai_shi_check_number)
                if bai_shi_check_number is None:
                    pass
                else:
                    bai_launch.find_element(By.XPATH, bai_shi_express_ensure_check_location).click()
                    bai_launch.get_screenshot_as_file('bai_shi_express_message_without_proxy.png')
                    time.sleep(2)
                    bai_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')

        except Exception as e:
            print(f'驱动启动失败:{e}')

    def bai_shi_express_use_proxy(bai_shi_check_number,bai_ip_instead):
        bai_launch = cite_search_start_contain_proxy(bai_ip_instead)
        try:
            bai_launch.get(bai_shi_express_check_url)
            bai_launch.minimize_window()
            bai_launch.implicitly_wait(120)
            try:
                bai_launch.find_element(By.XPATH, bai_shi_express_check_input_location).click()
                bai_launch.find_element(By.XPATH,bai_shi_express_check_input_location).send_keys(bai_shi_check_number)
                if bai_shi_check_number is None:
                    pass
                else:
                    bai_launch.find_element(By.XPATH, bai_shi_express_ensure_check_location).click()
                    bai_launch.get_screenshot_as_file('bai_shi_express_message_use_proxy.png')
                    time.sleep(2)
                    bai_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')
        except Exception as e:
            print(f'驱动启动失败:{e}')

    if bai_shi_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                bai_ip_instead_ = random.choice(been_versify_ip_pool)
                bai_shi_express_use_proxy(bai_shi_check_number=total_check_number,bai_ip_instead=bai_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')

    elif bai_shi_choose_mode == 'not_use_proxy':
        bai_shi_express_without_proxy(bai_shi_check_number=total_check_number)
    else:
        pass

####################bai_shi_express_message####################

def tian_tian_express(tian_tian_express_choose_mode,total_check_number):
    tian_tian_express_check_url = 'https://www.ickd.cn/tiantian.html'
    tian_tian_express_check_input_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[1]/input'
    tian_tian_express_ensure_check_location = '/html/body/div[3]/div[1]/div/div[3]/form/div/div[2]/input'

    def tian_tian_express_without_proxy(tian_tian_check_number):
        tian_launch = cite_search_start_no_sand_box()
        try:
            tian_launch.get(tian_tian_express_check_url)
            tian_launch.minimize_window()
            tian_launch.implicitly_wait(120)
            try:
                tian_launch.find_element(By.XPATH, tian_tian_express_check_input_location).click()
                tian_launch.find_element(By.XPATH, tian_tian_express_check_input_location).send_keys(tian_tian_check_number)
                if tian_tian_check_number is None:
                    pass
                else:
                    tian_launch.find_element(By.XPATH, tian_tian_express_ensure_check_location).click()
                    tian_launch.get_screenshot_as_file('tian_tian_express_message_without_proxy.png')
                    time.sleep(2)
                    tian_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')
        except Exception as e:
            print(f'驱动启动失败:{e}')

    def tian_tian_express_use_proxy(tian_check_number,tian_ip_instead):
        tian_launch = cite_search_start_contain_proxy(tian_ip_instead)
        try:
            tian_launch.get(tian_tian_express_check_url)
            tian_launch.minimize_window()
            tian_launch.implicitly_wait(120)
            try:
                tian_launch.find_element(By.XPATH, tian_tian_express_check_input_location).click()
                tian_launch.find_element(By.XPATH, tian_tian_express_check_input_location).send_keys(tian_check_number)
                if tian_check_number is None:
                    pass
                else:
                    tian_launch.find_element(By.XPATH, tian_tian_express_ensure_check_location).click()
                    tian_launch.get_screenshot_as_file('tian_tian_express_use_proxy.png')
                    time.sleep(2)
                    tian_launch.quit()
            except Exception as e:
                print(f'网页定位失败:{e}')
        except Exception as e:
            print(f'驱动启动失败:{e}')

    if tian_tian_express_choose_mode == 'use_proxy':
        try:
            if been_versify_ip_pool is None:
                pass
            else:
                tian_ip_instead_ = random.choice(been_versify_ip_pool)
                tian_tian_express_use_proxy(tian_check_number=total_check_number,tian_ip_instead=tian_ip_instead_)
        except Exception as e:
            print(f'代理池为空:{e}')
    elif tian_tian_express_choose_mode == 'not_use_proxy':
        tian_tian_express_without_proxy(tian_tian_check_number=total_check_number)
    else:
        pass

####################tian_tian_express_message####################