from django.shortcuts import render, redirect
from .models import Article
from django.http import Http404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as django_login
from django.contrib.auth import logout as django_logout

def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})

def get_article(request, article_id):
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {"post": post})
    except Article.DoesNotExist:
        raise Http404

def create_post(request):
    if request.user.is_anonymous:
        raise Http404

    if not request.method == "POST":
        return render(request, 'create_post.html', {})

    form = { 
        'text': request.POST["text"],
        'title': request.POST["title"] 
    }

    if form["text"] and form["title"]:
        dublicates = Article.objects.filter(title=form["title"])

        if dublicates.exists():
            form['errors'] = u"Статья с данным именем уже существует"
            return render(request, 'create_post.html', {'form': form})

        article = Article.objects.create(text=form["text"], title=form["title"], author=request.user)
        return redirect('get_article', article_id=article.id)
    else:
        form['errors'] = u"Не все поля заполнены"
        return render(request, 'create_post.html', {'form': form})

def register(request):
    if not request.user.is_anonymous:
        return redirect('archive')

    if not request.method == "POST":
        return render(request, 'register.html', {})

    form = { 
        'username': request.POST["username"],
        'email': request.POST["email"],
        'pass1': request.POST["pass1"],
        'pass2': request.POST["pass2"]
    }

    for field in form.values():
        if not field:
            form['errors'] = u"Не все поля заполненны"
            return render(request, 'register.html', {'form': form})

    try:
        User.objects.get(username=form["username"])
        form['errors'] = u"Пользователь с таким именем уже есть"
        return render(request, 'register.html', {'form': form})
    except User.DoesNotExist:
        pass

    if not form["pass1"] == form["pass2"]:
        form['errors'] = u"Пароли не совпадают"
        return render(request, 'register.html', {'form': form})

    User.objects.create_user(form["username"], form["email"], form["pass1"])
    return redirect('archive')

def login(request):
    if not request.user.is_anonymous:
        return redirect('archive')

    if not request.method == "POST":
        return render(request, 'login.html', {})

    form = { 
        'username': request.POST["username"],
        'password': request.POST["password"],
    }

    for field in form.values():
        if not field:
            form['errors'] = u"Не все поля заполненны"
            return render(request, 'login.html', {'form': form})

    user = authenticate(username=form["username"], password=form["password"])
    if type(user) is not User:
        form['errors'] = u"Аккаунта с данным логином не существует или неверный пароль"
        return render(request, 'login.html', {'form': form})

    django_login(request, user)
    return redirect('archive')

def logout(request):
    django_logout(request)
    return redirect('archive')
