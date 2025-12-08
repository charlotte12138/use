import re
import time
import requests
import csv
from urllib.parse import urljoin  # 用于正确拼接URL
import warnings

# 忽略SSL证书警告（网站可能存在证书不规范问题）
warnings.filterwarnings('ignore', message='Unverified HTTPS request')

# -------------------------- 配置项（集中管理，便于修改） --------------------------
BASE_URL = "https://dydytt.net/index.htm"
HEADERS = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0",
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Connection": "keep-alive",
    "referer": "https://dydytt.net/"
}
CSV_PATH = r"E:\python_pachong\数据爬取\dytt.csv"
SLEEP_TIME = 1  # 爬取间隔（秒），避免请求过于频繁

# -------------------------- 正则表达式编译（提前编译，提升匹配效率） --------------------------
# 匹配"最新动漫资源推荐"区域的核心内容
obj1 = re.compile(
    r'class="title_all"><p>最新动漫资源推荐</p></div>.*?<ul>(?P<totel>.*?)</ul>',
    re.S  # re.S让.匹配包括换行符在内的所有字符
)
# 从推荐区域中提取单条资源的URL和名称
obj2 = re.compile(r"<a href='(?P<url_>.*?)'>(?P<name>.*?)</a>")
# （预留）匹配详情页标题（当前逻辑未使用，保留编译）
obj3 = re.compile(r'<div class="title_all"><h1><font color=#07519a>(?P<name>.*?)</font></h1></div>')


def get_html(url, head):
    try:
        resp = requests.get(url=url, headers=head, verify=False)  # verify=False跳过SSL验证
        resp.encoding = "gb2312"  # 电影天堂网站编码为gb2312，避免中文乱码
        # 若返回内容为空，判定为请求失败
        if not resp.text:
            print(f"❌ 请求失败：{url} 页面内容为空")
            return None
        return resp.text
    except Exception as e:
        print(f"❌ 请求异常：{url} - {str(e)}")
        return None


# -------------------------- 主爬取逻辑 --------------------------
if __name__ == "__main__":
    print("=" * 50)
    print("开始爬取 电影天堂 最新动漫资源...")
    print("=" * 50)

    # 打开CSV文件准备写入（w+模式：覆盖写入，不存在则创建）
    with open(CSV_PATH, "w+", encoding="utf-8", newline="") as f:
        csv_writer = csv.writer(f)
        # 写入CSV表头
        csv_writer.writerow(["标题", "详情链接"])

        # 1. 获取首页HTML内容
        home_html = get_html(url=BASE_URL, head=HEADERS)
        if not home_html:
            print("❌ 首页获取失败，爬取终止")
            exit()

        # 2. 提取"最新动漫资源推荐"区域的内容
        total_match = obj1.finditer(home_html)
        # 处理推荐区域（若未匹配到，提示无数据）
        if not total_match:
            print("❌ 未找到'最新动漫资源推荐'区域，爬取终止")
            exit()

        # 3. 解析基础URL（用于拼接相对路径）
        # 示例：BASE_URL=xxx/index.htm → 截取到xxx/作为基础路径
        url_head = BASE_URL.rsplit('/', 1)[0] + "/"  # 补充/，确保路径格式正确

        # 4. 遍历提取单条资源并写入CSV
        resource_count = 0  # 计数：统计爬取到的资源数量
        for total in total_match:
            # 提取推荐区域内的所有资源条目
            resource_list = obj2.finditer(total.group('totel'))
            for resource in resource_list:
                # 将匹配结果转为字典（url_: 相对路径, name: 资源标题）
                resource_dict = resource.groupdict()
                # 拼接完整的详情页URL
                resource_dict['url_'] = urljoin(url_head, resource_dict['url_'])
                # 写入CSV（标题、详情链接）
                csv_writer.writerow([resource_dict['name'], resource_dict['url_']])
                # 打印爬取日志（便于跟踪进度）
                print(f"✅ 已爬取：{resource_dict['name']} - {resource_dict['url_']}")
                resource_count += 1
                # 爬取间隔：避免给服务器造成过大压力
                time.sleep(SLEEP_TIME)

        # 爬取结束提示
        print("=" * 50)
        print(f"爬取完成！共获取 {resource_count} 条动漫资源")
        print(f"数据已保存至：{CSV_PATH}")
        print("=" * 50)
