from django.urls import path
from .views import test_view,set_data_parse_all,delete_old_data
from . import views
urlpatterns = [
    path('',test_view,name="home"),
    path('parse/',set_data_parse_all),
    path('del/',delete_old_data),
    path('sub/',views.view_post),
    path('sub!/',views.view_field_redirect,name='not-subscribed')
]
