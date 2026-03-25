from django.contrib import admin

# Register your models here.


from .models import Article, Content,ContentPrice

admin.site.register(Article)
admin.site.register(Content)
admin.site.register(ContentPrice)