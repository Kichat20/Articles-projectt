from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from .forms import ArticleForm

# 1. Отображение всех статей (/articles)
def article_list(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'articles/article_list.html', {'articles': articles})

# 2. Создание статьи (/articles/create)
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm()
    return render(request, 'articles/article_form.html', {'form': form, 'title': 'Создание статьи'})

# 3. Редактирование статьи (/articles/<id>/edit)
def article_edit(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm(instance=article)
    return render(request, 'articles/article_form.html', {'form': form, 'title': 'Редактирование статьи'})


def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.method == 'POST':
        article.delete()
        return redirect('article_list')

    return redirect('article_list')