from bs4 import BeautifulSoup, Tag
import requests



site1 = "https://ria.ru/world/"

site2 = "https://www.zakon.kz/finansy/"

site3 = "https://tengrinews.kz/news/"


# time parse 4 on day
# 06 12 18 00

class ParsedData:
    title : str
    link : str
    img_url : str
    def __init__(self,title,link,img_url=None):
        self.title = title
        self.link = link
        self.img_url = img_url
        
    def get_data(self):
        return {
            "title":self.title,
            "link":self.link
        }

def get_html(url):
    request =  requests.get(url)
    if request.status_code == 200:
        return request.text
    else:
        print("ошибка при скачиваний")
        return False

def set_bs4(html):
    return BeautifulSoup(html,"lxml")

def parse1(html):
    bs4 = set_bs4(html)
    contents : list[Tag] = bs4.find_all("div",class_="list-item__content")
    print(len(contents))
    links = []
    for content in contents:
        a_tag : Tag = content.find("a",class_="list-item__title color-font-hover-only")
        img : Tag = content.find("img",class_="responsive_img m-list-img")
        
        link = a_tag.attrs.get("href")
        text = a_tag.get_text(strip=True)
        
        img_url = img.attrs.get("src")
        
        links.append(ParsedData(text,link,img_url))
    return links
        
def parse2(html):
    bs4 = set_bs4(html)
    contents : list[Tag] = bs4.find_all("div",class_="news-item")
    
    links = []
    for content in contents:
        img_tag = content.find("img",class_="newscard__image")
        a_tag = content.find("a",class_="newscard_link")
        
        link =  "https://www.zakon.kz"+a_tag.attrs.get("href")
        text = a_tag.find("div",class_="newscard__title").get_text(strip=True)
        
        img_url = img_tag.attrs.get("src")
        links.append(ParsedData(text,link,img_url))
    return links
   
def parse3(html):
    bs4 = set_bs4(html)
    bs4 = set_bs4(html)
    contents : list[Tag] = bs4.find_all("div",class_="content_main_item")
    
    links = []
    for content in contents:
        span_tag = content.find("span",class_="content_main_item_title")
        img_tag = content.find("img",class_="content_main_item_img object-cover h-auto aspect-[16/9]")
        
        a = span_tag.find("a")
        link =  "https://tengrinews.kz/news" + a.attrs.get("href")
        text = a.get_text(strip=True)
        
        img_url = img_tag.attrs.get("src")
        
        links.append(ParsedData(text,link,img_url))
    return links

def parse_all() -> list[ParsedData] :
    data = []
    
    html3 = get_html(site3)
    if html3:
        data = data + parse3(html3)
    html1 = get_html(site1)
    if html1:
        data = data + parse1(html1)
    html2 = get_html(site2)
    if html2:
        data = data + parse2(html2)
    return data
    
