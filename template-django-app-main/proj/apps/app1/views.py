from django.shortcuts import render, redirect
from django.http.request import HttpRequest
from django.db.models.manager import BaseManager
from .models import Article
from django.contrib.auth.decorators import login_required, permission_required

from proj import settings


from .models import Content,ContentPrice

from .tasks import (
    update_news,
    delete_old_data as del_data
)



from django.contrib.auth.decorators import user_passes_test

def is_superuser(user):
    return user.is_authenticated and user.is_superuser

def is_subscribed(user):
    return user.is_authenticated and user.is_subscribed

def is_not_subscribed(user):
    return not is_subscribed(user)

@user_passes_test(is_superuser)
def superuser_only_view(request):
    ...
    

@user_passes_test(is_subscribed,login_url='/sub!/',redirect_field_name='not-subscribed')
def view_post(request:HttpRequest):
    msgs = [
        'you',
        'are',
        'subscribed'
    ]
    content = Content.objects.all()[:20]
    return render(request,"pages/users-page.html",context={'messages':msgs,'text':'Вы подписаны','content':content})
 
@login_required()
@user_passes_test(is_not_subscribed,'/')
def view_field_redirect(request:HttpRequest):
    content,_ = ContentPrice.objects.get_or_create(price=1200.0,title="Подписка на платный контент")
    context = {
        'price':content.price,
        'description':content.description,
        'external_id':content.id,
        'email':request.user.email,
        'terminal_id':settings.CLOUD_PAYMENTS_PUBLIC_ID
    }
    return render(request,"pages/payment-page.html",context)
    
    
    

# Create your views here.

class NewsModel:
    def __init__(self,title,link,parse_at,img_url=None):
        self.title = title
        self.link = link
        self.parse_at = parse_at
        self.img_url = img_url
        pass
def serialize_model(news:BaseManager[Article]):
    res = []
    for elem in news:
        res.append(
            NewsModel(
                title=elem.title,
                link=elem.link,
                parse_at=elem.parse_at,
                img_url=elem.img_url
            )
        )
    return res


class Usermodel():
    def __init__(self,username,is_superuser,**kwargs):
        self.username = username
        self.is_superuser = is_superuser
        pass

def serializer_user(user):
    return Usermodel(
        username=user.username,
        is_superuser=user.is_superuser
    )

def test_view(request:HttpRequest):
    news = Article.objects.all()
    serialized = serialize_model(news)
    user = serializer_user(request.user)
    return render(request,"main/main.html",{"news":serialized,"user":user})
    

@permission_required(['log entry'])
def set_data_parse_all(request):
    update_news.delay()
    return redirect("/")

@permission_required(['log entry'])
def delete_old_data(request):
    del_data.delay()
    return redirect("/")


