from django.shortcuts import render, redirect, HttpResponse
from myblog.models import blogpost
from django.contrib import messages 
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render
from .form import BlogForm

# Create your views here.

# def index(request):
#     userpost_data = blogpost.objects.filter(draft=False)
#     data = {'form': userpost_data}
#     form = blogpost.objects.order_by('-created_at')
#     return render(request, 'home.html', data)

#  recent_posts = BlogPost.objects.order_by('-created_at')[:3]
#     form = BlogPost.objects.order_by('-created_at')
#     return render(request, 'home.html', {'recent_posts': recent_posts, 'form': form})


def index(request):
    static_carousel_content = [
        {
            'image': '/static/images/laptop.jpg',
            'title': 'Welcome to Blog Website',
            'subtitle': 'Share your thoughts and ideas with the world.',
            'button_text': 'Create Post',
            'button_url': "{% url 'Login' %}",  
        },
    ]

    recent_user_posts = blogpost.objects.filter(draft=False).order_by('-created_at')
    carousel_items = static_carousel_content + list(recent_user_posts)

    data = {'carousel_items': carousel_items, 'form': recent_user_posts}
    return render(request, 'home.html', data)

# def index(request):
    
#      static_carousel_content = [
#          {
#              'image': '/static/images/laptop.jpg',
#              'title': 'Welcome to Blog Website',
#              'subtitle': 'Share your thoughts and ideas with the world.',
#              'button_text': 'Create Post',
#              'button_url': "{% url 'Login' %}",  
#          },
#      ]
#       # Get the three most recent user blog posts for the carousel
#      recent_user_posts_carousel = blogpost.objects.filter(draft=False).order_by('-created_at')[1:4]
#      carousel_items = static_carousel_content + list(recent_user_posts_carousel)

#       # Get all user blog posts without limiting the number for display below the carousel
#      all_user_posts = blogpost.objects.filter(draft=False).order_by('-created_at')

#     # Combine carousel content and all user posts
#      carousel_and_posts = {'carousel_items': carousel_items, 'form': all_user_posts}

#      return render(request, 'home.html', carousel_and_posts)


def about(request):
      return render (request,'about.html')

def contact(request):
      return render (request,'contact.html')

# def Login(request):
#       if request.method == "POST":
#             username= request.POST['username']
#             psw1= request.POST['psw']
#             user=authenticate(request,username=username,password=psw1)
#             if user is not None:
#                    login(request,user)
#                    return redirect('dashboard')
#                    messages.success(request, "Your login successfully.")
#             else:return messages.error(request, "Incorrect login information")
#       return render(request, 'login.html')
def Login(request):
    if request.method == "POST":
        username = request.POST['username']
        psw1 = request.POST['psw']
        user = authenticate(request, username=username, password=psw1)

        if user is not None:
            login(request, user)
            messages.success(request, "You have logged in successfully.")
            return redirect('userdashboard')  # ✅ match your urls.py name
        else:
            messages.error(request, "Incorrect login information")
            return render(request, 'login.html')  # ✅ render again if login fails

    return render(request, 'login.html')  # GET request renders login page 
     
def signup(request):
      if request.method == "POST":
            email = request.POST['email']
            username = request.POST['username']
            pass1 = request.POST['psw1']
            pass2 = request.POST['con_psw']

            user = User.objects.filter(username=username)
            if user.exists():
                   messages.info(request, "username alreday taken.")
                   return redirect('signup')
            
            if pass1!=pass2:
               messages.success(request, "Your password and confirm password are not same!")
               
            else:
              my_user = User.objects.create_user(username,email,pass1)
              my_user.save()
              messages.success(request, "user created thier account successfully.")

            return redirect('Login')
      return render (request,'Signup.html')

# def userdashboard(request):
#       group_name = request.user.groups.all()
#       group_users = User.objects.filter(groups= group_name[0])
#       print('user group: ', group_name[0])
#       print('group users: ', group_users)
#       userpost_data = blogpost.objects.filter(author=request.user)
#       data={'form':userpost_data}
#       return render (request,'userdashboard.html',data)
def userdashboard(request):
    groups = request.user.groups.all()
    if groups.exists():  # check if user has at least one group
        group_name = groups[0]
        group_users = User.objects.filter(groups=group_name)
        print('user group: ', group_name)
        print('group users: ', group_users)
    else:
        group_name = None
        group_users = User.objects.none()  # empty queryset

    userpost_data = blogpost.objects.filter(author=request.user)
    data = {'form': userpost_data, 'group_name': group_name, 'group_users': group_users}
    return render(request, 'userdashboard.html', data)

def about(request):
      return render (request,'about.html')
def contact(request):
      return render (request,'contact.html')

def cheeeeer(request):
      return render (request,'cheeeeer.html')

def blogdetails(request,blogid):
       blog_data =blogpost.objects.filter(id=blogid)
       data={'form':blog_data}
       return render(request,'blogdetails.html', data)

# def createpost(request):
#       if request.method == "POST":
#             title = request.POST['title']
#             blog_img = request.FILES['image']
#             post = request.POST['postbody']
#             post = blogpost.objects.create(title=title, image=blog_img, postbody=post)
#             post.save()
#             print(request.POST)
#             messages.success(request, "Your post create successfully.")
#             return render(request, 'createpost.html')
#       else:
#             return render(request, 'createpost.html')

# def createpost(request):
#     if request.method == "POST":
#         title = request.POST.get('title')
#         blog_img = request.FILES.get('image')
#         post_body = request.POST.get('postbody')
#         draft = 'save_draft' in request.POST
#         author = request.user
        
#         post = blogpost(title=title, image=blog_img, postbody=post_body, draft=draft, author=author)
#         post.save()

#         messages.success(request, "Your post was created successfully.")
#         return redirect('userdashboard')
#     else:
        
#         return render(request, 'createpost.html')
    
def createpost(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
         title = form.cleaned_data['title']
         blog_img = form.cleaned_data['image']
         post_body = form.cleaned_data['postbody']
         draft = 'save_draft' in request.POST
         author = request.user

        post = blogpost(title=title, image=blog_img, postbody=post_body, draft=draft, author=author)
        post.save()

        messages.success(request, "Your post was created successfully.")
        return redirect('userdashboard')
    else:
        form = BlogForm()
    return render(request, 'createpost.html', {'form': form})


    
def view_post(request):
      viewpost_data = blogpost.objects.filter(Q(author=request.user) & Q(draft=False))
      data={'form':viewpost_data}
      return render ( request, 'view_post.html',data)

def draft_post(request):
      draftpost_data = blogpost.objects.filter(Q(author=request.user) & Q(draft=True))
      data={'form':draftpost_data}
      return render (request,'draft_post.html',data)

def Logout_page(request):
      logout(request)
      return redirect('Login')