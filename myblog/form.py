from django import forms
from ckeditor.fields import RichTextFormField
from ckeditor.widgets import CKEditorWidget

class BlogForm(forms.Form):
    title = forms.CharField(max_length=100)
    image = forms.ImageField()
    postbody = forms.CharField(widget=CKEditorWidget())


# class BlogForm(forms.Form):
#     class Meta:
#         widgets = {

#             'postbody': RichTextFormField(),
#         }