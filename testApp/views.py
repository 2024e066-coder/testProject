from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from .models import Post
from django.shortcuts import redirect
from .forms import PostForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm

def timeline(request):
    query = request.GET.get('q')
    if query:
        posts = Post.objects.filter(content__icontains=query).order_by('-created_at')
    else:
        posts = Post.objects.all().order_by('-created_at')
    context = {
        'posts': posts,
        'query': query, # 検索キーワードをテンプレートに渡す
}
    return render(request, 'timeline.html', context)

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'post_detail.html', {'post': post})

@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            print("投稿者: " + str(post.author))
            print("投稿文: " + str(post.content))
            return redirect('timeline')
    else:
        form = PostForm()

    return render(request, 'post_create.html', {'form': form})

def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk) # 権限チェック：投稿者とログインユーザーが一致しない場合はリダイレクト
    if request.user != post.author:
        return redirect('post_detail', pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_detail', pk=pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'post_edit.html', {'form': form, 'post': post})

def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user != post.author:
        return redirect('post_detail', pk=pk)
    if request.method == 'POST':
        post.delete() # データを削除
        return redirect('timeline') # タイムラインにリダイレクト
    return render(request, 'post_confirm_delete.html', {'post': post})

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login') # 登録成功後はログインページへ
    template_name = 'signup.html'







import requests
from django.shortcuts import render

def pokemon_search(request):
    pokemon_info = None
    error = None

    if request.method == "POST":
        name = request.POST.get("name").lower()

        url = f"https://pokeapi.co/api/v2/pokemon/{name}"

        try:
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()
                pokemon_info = {
                    "name": data["name"],
                    "image": data["sprites"]["front_default"],
                    "types": [t["type"]["name"] for t in data["types"]],
                    "height": data["height"],
                    "weight": data["weight"],
                    "base_experience": data["base_experience"]
                }
            else:
                error = f"「{name}」は見つかりませんでした。"

        except Exception as e:
            error = "API の取得中にエラーが発生しました。"

    return render(
        request,
        "pokemon_search.html",
        {"pokemon": pokemon_info, "error": error},
    )


