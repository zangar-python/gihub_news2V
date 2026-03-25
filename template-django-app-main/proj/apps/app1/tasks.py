from celery import shared_task



@shared_task
def update_news():
    print("Test")
    from .parse_service import parse_all, ParsedData
    from .models import Article
    
    
    
    print("Test2")
    
    data : list[ParsedData] = parse_all()
    print("Test3")
    
    for elem in data:
        Article.objects.get_or_create(
            title=elem.title,
            link=elem.link,
            img_url=elem.img_url
        )
    print("Test4")
    

@shared_task
def delete_old_data():
    from .models import Article
    from datetime import timedelta, date
    
    old = date.today() - timedelta(days=3)
    delete_count = Article.objects.filter(parse_at__date__lt=old).delete()[0]
    print("Deleted :",delete_count)