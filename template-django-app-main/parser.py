from bs4 import BeautifulSoup, Tag
# import bs4

import requests


# time parse 4 on day
# 06 12 18 00

def get_html(url):
    request =  requests.get(url)
    if request.status_code == 200:
        return request.text
    else:
        print("ошибка при скачиваний")
        return False
    
def set_bs4(html):
    return BeautifulSoup(html,"lxml")
    

# def parse(html):
#     bs4 = set_bs4(html)
#     contents : list[Tag] = bs4.find_all("a",class_="list-item__title color-font-hover-only")
#     print(len(contents))
#     links = []
#     for content in contents:
#         link = content.attrs.get("href")
#         text = content.get_text(strip=True)
#         print(link,text)
#         print()
#         links.append({
#             "link":link,
#             "text":text
#         })
#     return links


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
        print(text,link,img_url)
        # links.append(ParsedData(text,link,img_url))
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
        # links.append(ParsedData(text,link))
    return links
   
def parse3(html):
    bs4 = set_bs4(html)
    bs4 = set_bs4(html)
    # contents : list[Tag] = bs4.find_all("span",class_="content_main_item_title")
    contents : list[Tag] = bs4.find_all("div",class_="content_main_item")
    
    links = []
    for content in contents:
        span_tag = content.find("span",class_="content_main_item_title")
        img_tag = content.find("img",class_="content_main_item_img object-cover h-auto aspect-[16/9]")
        
        
        a = span_tag.find("a")
        link =  "https://tengrinews.kz/news" + a.attrs.get("href")
        text = a.get_text(strip=True)
        
        img_url = img_tag.attrs.get("src")
        print(link,text,img_url)
        # links.append(ParsedData(text,link))
    return links
    
# site1 = "https://ria.ru/world/"

# site2 = "https://www.zakon.kz/finansy/"

# site3 = "https://tengrinews.kz/news/"

# html3 = get_html(site3)
# if html3:
#     parse3(html3)

# html1 = get_html(site1)
# if html1:
#     parse1(html1)
    
# html2 = get_html(site2)
# if html2:
#     parse2(html2)




def parse_solo1(html):
    bs = BeautifulSoup(html,"lxml")
    all_content = bs.find("div",class_="content").get_text()
    print(all_content)

def parse_solo2(html):
    bs = BeautifulSoup(html,"lxml")
    main_content = bs.find("div",class_="layout-article__main-over")
    all_content = main_content.find_all("div",class_="artice__text")
    result = ""
    for content in all_content:
        result += content.text
    print(result)


site1 = "https://www.zakon.kz/finansy/6509614-posobiya2026-skolko-poluchayut-kazakhstantsy-po-invalidnosti-i-potere-kormiltsa.html"

site2 = "https://ria.ru/20260302/vengriya-2077926854.html"

# html1 = get_html(site1)
# if html1:
#     parse_solo1(html1)

html2 = get_html(site2)
if html2:
    parse_solo1(html2)
