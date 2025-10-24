from django.http import HttpResponse
from django.shortcuts import render
from .models import User, Blogpost
from .forms import Blogpostform

# Returning form as Http response 
def simpleform(request):
    return HttpResponse(f"""
    <form method="POST">
    <label for="textbox1">Text Box 1:</label>
                        <input type="text" id="textbox1" name="textbox1"><br>
    <label for="textbox2">Text Box 2:</label>
                        <input type="text" id="textbox2" name="textbox2"><br>
    <input type="submit" value="Submit">
                        </form>
    """)
def signup(request):
    Account_verified = False

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # ✅ Create user safely
        user = User.objects.create(username=username, email=email, password=password)
        user.save()
        Account_verified = True
    return render(request, "signup.html", {"Account_verified": Account_verified})

def insertblogpost(request):
    blog_created = False
    if request.method == "POST":
        form = Blogpostform(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            blog_created = True
    else:
        form = Blogpostform()
    return render(request, "insertblogpost.html", {"form": form, "blog_created": blog_created})

def blogposts(request):
    posts=Blogpost.objects.all()
    return render(request,'blogposts.html',{'posts':posts})

def blogpost_details(request,id):
    post=Blogpost.objects.get(pk=id)
    return render(request,'blogpost_details.html',{'post':post})

#cookies
def setcookie(request):
    response=HttpResponse("Cookie Set")
    response.set_cookie('name','manoj',max_age=300)
    response.set_cookie('marks',90,max_age=300)
    return response
def get_cookie(request):
    cookie_value1 = request.COOKIES.get('name')
    cookie_value2 = request.COOKIES.get('marks')
    if cookie_value1 or cookie_value2:
        return HttpResponse(f"Cookie 1: {cookie_value1}, Cookie 2: {cookie_value2}")
    else:
        return HttpResponse("No cookies found")
    return HttpResponse("No cookies found")
def delete_cookie(request):
    response = HttpResponse("Cookie Deleted")
    response.delete_cookie('name')
    return response

#sessions
def set_session(request):
    request.session['username']='Anuj'
    request.session['email']='anuj@example.com'
    return HttpResponse("Session Set")
def get_session(request):
    username = request.session.get('username')
    email = request.session.get('email')
    if username and email:
        return HttpResponse(f"Username: {username}, Email: {email}")
    else:
        return HttpResponse("No session data found")
    
def delete_session(request):
    request.session.flush()
    return HttpResponse("Session Deleted")