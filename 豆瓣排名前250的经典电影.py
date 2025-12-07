import csv, requests, re

# 目标，提取前250部电影，将上映年份，片名，主演，观看连接保存到csv文件中
# 前置准备：明确网站，请求头代理浏览器，参数设置
url = "https://movie.douban.com/top250"
head = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"
}

#  预加载正则匹配，实现匹配规则复用
obj = re.compile(
    r'<span class="title">(?P<name>.*?)</span>.*?'
    r'<br>(?P<year>.*?)&nbsp.*?'
    r'&nbsp;/&nbsp;(?P<category>.*?)</p>.*?v:average">(?P<score>.*?)</span>', re.S)

with open("film.csv", "w+", encoding="utf-8", newline="") as f:
    f.writelines("电影名称，上映年份，电影类型，电影评分\n")
    for i in range(0, 250, 25):
        parm = {
            "start": i,  # 默认首页
            "filter": ""
        }
        resp = requests.get(url=url, headers=head, params=parm)

        content = resp.text
        # dic = obj.findall(content)
        # print(dic)
        dic = obj.finditer(content)

        for x in dic:
            top = x.groupdict()
            top["year"] = top["year"].strip()
            top["category"] = top["category"].replace("\n", "").strip()
            top["score"] = top["score"].replace("\n", "").strip()
            # 创建csv对象
            line = csv.writer(f)
            line.writerow(top.values())
