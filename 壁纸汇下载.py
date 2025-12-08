import os
import time

import requests
from bs4 import BeautifulSoup

url = "https://www.bizhihui.com/likeall.html"

header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"
}

resp_html = requests.get(url, header)

pi1 = BeautifulSoup(resp_html.text, "html.parser")
first = pi1.find("ul", class_="clear")  # 捕获ul元素
second = first.find_all("a", class_="item-img")
print(len(second))
#
# E:\python_pachong\数据爬取\picture

dir = os.path.abspath(__file__)
s = os.path.dirname(dir)
print("#" * 60)
directory = input("请输入保存名称：")
print("#" * 60)
dir_path = os.path.join(s, directory)
if os.path.isdir(dir_path):
    print("文件夹已经存在，正在写入……")
else:
    print("文件夹不存在，正在创建文件夹")
    os.mkdir(dir_path)
    print("文件夹已经准备完成")
print("#" * 60)

success = 0
filure = 0
totel = 0
for i in second:
    download = i.get("href")
    download_html = requests.get(download, header)
    # 获取作品名称
    pi2 = BeautifulSoup(download_html.text, "html.parser")
    title = pi2.find("meta", attrs={"name": "keywords"})
    name = title["content"][0:3]
    name = name + ".jpg"
    # 获取作品下载连接
    pi3 = BeautifulSoup(download_html.text, "html.parser")
    download_first = pi3.find("div", class_="shadow-list")
    download_second = download_first.find("a")
    download_url = download_second.get("href")
    path = os.path.join(dir_path, name)
    content = requests.get(download_url, header)
    with open(path, "wb+") as f:
        f.write(content.content)
        if os.path.isfile(path):
            success += 1
            print(f"{name}图片已下载完成")
        else:
            filure += 1
            print(f"{name}图片已下载失败")
    totel += 1
    time.sleep(1)

print(f"当前任务：{totel}个，已完成：{success}个，失败{filure}个")
