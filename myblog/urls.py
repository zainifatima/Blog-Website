from django.contrib import admin
from django.urls import path
from myblog import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    
   path('',views.index, name='index'),
   path("Login",views.Login, name='Login'),
   path("signup",views.signup, name='signup'),
   path("Logout_page",views.Logout_page, name='Logout'),
   path("about",views.about, name='about'),
   path("contact",views.contact, name='contact'),
   path("userdashboard",views.userdashboard, name='userdashboard'),
   path("createpost",views.createpost, name='createpost'),
   path("view_post",views.view_post, name='view_post'),
   path("draft_post",views.draft_post, name='draft_post'),
   path("cheeeeer",views.cheeeeer, name='cheeeeer'),
   path("blogdetails/<int:blogid>",views.blogdetails, name='blogdetails')
   ]

if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)