from django.shortcuts import render, redirect
from .models import Article
from django.http import Http404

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
