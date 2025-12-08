from lxml import etree
import requests

# 等效于from lxml import html
# etree = html.etree

url = "https://www.zbj.com/fw/?k=Saas"

header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"
}

resp = requests.get(url, header)
resp.encoding = 'utf-8'

et = etree.HTML(resp.text)

ex = et.xpath('/html/body//div[@class="search-result-list-service"]/div')
for i in ex:
    info = []
    price = i.xpath('.//div[@class="price"]//text()')[0]
    n = i.xpath('.//div[@class="name-pic-box"]//text()')[0]
    name = "".join(n)

    bussins = i.xpath('.//div[@class="shop-info text-overflow-line"]/text()')[0]
    info.append(price)
    info.append(name)
    info.append(bussins)
    print(info)
