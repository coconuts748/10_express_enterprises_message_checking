import requests
import json

been_versify_ip_pool = []

def creat_default_ip_pool(source_url):
    original_ip_pool_here = []
    r = requests.get(source_url)
    r_to_json = r.json()
    try:
        ip_data = r_to_json['data']
        ip_proxy_list_source = ip_data['proxy_list']
        for i in ip_proxy_list_source:
            # print(i)
            each_ip = i['ip']
            each_port = i['port']
            combined_ip = f'{each_ip}:{each_port}'
            # print(combined_ip)
            original_ip_pool_here.append(combined_ip)
            # print('(_^'*44)
        print('all origin ips stored successfully')
    except Exception as e:
        print(f'ip搜索失败:{e}')

    #####versify_here############
    try:
        for ip in original_ip_pool_here:
            proxy_ip = {
                'https':'http://' + ip,
                'http':'http://' + ip
            }
            versify_url = 'https://www.baidu.com/'
            versify_response = requests.get(versify_url, proxies=proxy_ip)
            if versify_response.status_code == 200:
                been_versify_ip_pool.append(ip)
                print(f'{ip}___is okay')

        print('all versify ips stored successfully')
    except Exception as e:
        print(f'somthing wrong:{e}')

# creat_default_ip_pool('http://www.zdopen.com/ShortProxy/GetIP/?api=202509182024594693&akey=d38815d77ad78052&count=10&fitter=1&timespan=5&type=3')