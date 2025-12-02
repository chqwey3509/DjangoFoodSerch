from django.shortcuts import render
from django.http import HttpResponse
import requests
import json

def home(request):
    return render(request,'home.html', {'name':'PeppaPig'})

def add(request):
    val1 = int(request.GET['num1'])  # 根據add得到數字一，並轉為數字(int)
    val2 = int(request.GET['num2'])  # 根據add得到數字二
    res = val1 + val2  # 兩者相加
    return render(request,'result.html', {'result':res})  # 回傳結果到另一個頁面

def search(request):

    word=''
    M_url = 'https://disco.deliveryhero.io/search/api/v1/feed'
    x = 22.7487326
    y = 120.3320334
    x = float(request.GET['lon'])
    y = float(request.GET['lat'])

    #if x == "" or y == '':
        #x = 22.7487326
        #y = 120.3320334

    #else:
        #x = float(request.GET['lon'])
        #y = float(request.GET['lat'])

    keyword = str(request.GET['q'])
    # 檢查是否有提交關鍵字
    if keyword == '':
        return HttpResponse('請輸入關鍵字！')
    request.encoding = 'utf-8'
    #if not 'q' in request.GET :
    #    return HttpResponse('你提交了空表單'+ '\n')

    NumOfLimit = 48
    Shop_Name = ''
    # for i in range(1,):
    payload = {
        'q': keyword,
        'location': {
            'point': {
                'longitude': y,  # 經度
                'latitude': x  # 緯度
            }
        },
        'config': 'Variant17',
        'vertical_types': ['restaurants'],
        'include_component_types': ['vendors'],
        'include_fields': ['feed'],
        'language_id': '6',
        'opening_type': 'delivery',
        'platform': 'web',
        'language_code': 'zh',
        'customer_type': 'regular',
        'limit': NumOfLimit,  # 一次最多顯示幾筆(預設 48 筆)
        'offset': 0,  # 偏移值，想要獲取更多資料時使用
        'dynamic_pricing': 0,
        'brand': 'foodpanda',
        'country_code': 'tw',
        'use_free_delivery_label': False
    }
    headers = {
        'content-type': "application/json",
    }

    r = requests.post(url=M_url, data=json.dumps(payload), headers=headers)
    if r.status_code == requests.codes.ok:
        if keyword != '':
            data = r.json()
            restaurants = data['feed']['items'][0]['items']
            count = 0
            for restaurant in restaurants[:10]:

                count = count + 1

                Shop_Name = restaurant['code']

                S_url = "https://tw.fd-api.com/api/v5/vendors/" + Shop_Name + "?include=menus&language_id=6&dynamic_pricing=0&opening_type=delivery&basket_currency=TWD"
                href = "https://www.foodpanda.com.tw/restaurant/" + Shop_Name
                res = requests.get(S_url)
                data = json.loads(res.text)

                # 計算食物種類
                menu_categories = (((data['data'])['menus'])[0])['menu_categories']
                # print(len(menu_categories))
                temp = 0
                for i in range(0, len(menu_categories)):
                    count_in_category = (((((data['data'])['menus'])[0])['menu_categories'])[i])['products']
                    for j in range(0, len(count_in_category)):
                        NameOfFood = (((((((data['data'])['menus'])[0])['menu_categories'])[i])['products'])[j])['name']
                        if keyword in NameOfFood:
                            temp += 1
                            if temp == 1:
                                #word += ('</br> 第' + str(count) + '家  ')
                                 #if count!=1:
                                    #word += '</tr></table></br>'
                                word += '<h1>'+ str(restaurant['name']) + " <a href =" + href + ">點餐</a></h1>"
                                word += '</br><table width="400">' + '<tr><td><font size="5">品項</font></td><td align="center"><font size="5">價錢</font></td></tr>'
                            #if i == len(menu_categories):

                            if int((((((((((data['data'])['menus'])[0])['menu_categories'])[i])['products'])[j])[
                                'product_variations'])[0])['price'] + 0.5) != 0:  # 不顯示優惠資訊
                                word +=  '<tr>'
                                word +='<td>\t' + str(
                                    (((((((data['data'])['menus'])[0])['menu_categories'])[i])['products'])[j])[
                                        'name']) +'</td>'  # 顯示食物名稱
                                word += '<td align="center">$' + str(
                                    int((((((((((data['data'])['menus'])[0])['menu_categories'])[i])['products'])[j])[
                                        'product_variations'])[0])['price'] + 0.5)) + '</td>'  # 顯示食物價格
                word += '</tr></table></br>'
            #word += '</tr></table></br>'


    #return render(request,'result.html',{'result':word}) #一般的回傳值，無法顯示html語法
    #return HttpResponse(word)
    return HttpResponse(word) #要顯示html語法可以用這個