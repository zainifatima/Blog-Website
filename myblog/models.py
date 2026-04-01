from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField
# from ckeditor.widgets import CKEditorWidget

from django import forms

# Create your models here.
class blogpost(models.Model):
    title = models.CharField(max_length=100, null=True, blank=True)
    image = models.ImageField(upload_to="blog_img/", max_length=250 , null=True, default=None)
    postbody= RichTextField(null=True, blank=True,)   #,widget=CKEditorWidget()
    # postbody = models.CharField(max_length=250,null=True, blank=True)
    draft = models.BooleanField(default=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True,auto_now=False,blank=True, null=True)

    def __str__(self):
      return self.title