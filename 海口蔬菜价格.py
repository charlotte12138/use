import requests
from bs4 import BeautifulSoup

url = "http://hksclz.com/groceries/index"
header = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0"
}

time = input("""
格式：2025-08-07
请输入要查询的日期：     
""")
parm = {
    "date": time
}
res = requests.get(url=url, headers=header, params=parm)

pi = BeautifulSoup(res.text, "html.parser")

a = pi.find_all('table')
# 应为该页面有两个表，否则使用find()
for i in range(len(a)):
    b = a[i].find_all('tr')
    c = b[1:]
    for j in c:
        d = j.find_all('td')
        d[0] = d[0].text
        d[1] = d[1].text
        d[2] = d[2].text
        print(d)
