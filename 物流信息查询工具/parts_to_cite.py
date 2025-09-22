import hashlib
import json
import selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ChromeOptions

def creat_txt(text_name,text_content,text_encode,write_mode):
    try:
        print('creat_txt running ...')
        if text_name is None or text_content is None:
            print('文件内容错误')
            pass
        elif len(text_name) == 0 or len(text_content) == 0:
            print('文件内容错误')
            pass
        else:
            with open(f'{text_name}',write_mode,encoding=text_encode) as f:
                f.write(text_content)
                print('txt____done')
    except Exception as e:
        print(f'txt文件写入失败: {e}')

# test_content = 'sgaassjsjssj'
# creat_txt(text_name='text_txt.txt',text_content=test_content,text_encode='utf-8',write_mode='w')


def creat_json(json_name,json_content,write_mode):
    try:
        print('creat_json running ...')
        if json_name is None or json_content is None:
            print('文件内容错误')
            pass
        elif len(json_name) == 0 :
            # print(len(json_name))
            # print(len(json_content))
            print('文件内容错误1')
            pass
        else:
            try:
                # json_content_1 = json.dumps(json_content).encode('utf-8')
                # print(json_content_1)
                with open(f'{json_name}',write_mode) as f:
                    f.write(json.dumps(json_content,ensure_ascii=False).encode('utf-8'))
                    print('json____done')
            except Exception as e:
                print('内容序列化错误:{}'.format(e))

    except Exception as e:
        print(f'json文件写入失败{e}')

# test_json = {
#     'test_1' : 'test_2'
# }
# creat_json(json_name ='aqqweq.json',json_content=test_json,write_mode='wb')

def encrypt_content(waiting_for_encrypt):
    try:
        print('encrypt_content running ...')
        encrypt_header = 'encrypt_header'
        encrypt_content_1 = 'encrypt_content_1'
        encrypt_content_2 = 'encrypt_content_2'
        encrypt_end = 'encrypt_end'
        total_encrypt_content = f'{encrypt_header}{encrypt_content_1}{waiting_for_encrypt}{encrypt_content_2}{encrypt_end}'
        total_encrypt_content_1 = hashlib.md5(total_encrypt_content.encode('utf-8')).hexdigest()
        return total_encrypt_content_1

    except Exception as e :
        print(f'内容加密失败:{e}')


def cite_search_start_no_sand_box():
    options = ChromeOptions()
    options.add_argument('--no-sandbox')
    options.add_experimental_option('detach', True)
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    options.add_experimental_option('useAutomationExtension', False)
    chrome = webdriver.Chrome(options=options, service=Service('chromedriver.exe'))
    chrome.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
        'source': 'Object.defineProperty(navigable, "webdriver", {get: () => undefined})"'
    })
    return chrome

def cite_search_start_contain_proxy(driver_proxy):
    options = ChromeOptions()
    options.add_argument('--proxy-server=http://' + driver_proxy)
    options.add_experimental_option('detach', False)
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    options.add_experimental_option('useAutomationExtension', False)
    chrome = webdriver.Chrome(options=options, service=Service('chromedriver.exe'))
    chrome.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
        'source': 'Object.defineProperty(navigable, "webdriver", {get: () => undefined})"'
    })
    return chrome



