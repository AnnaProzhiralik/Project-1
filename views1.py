from django.shortcuts import render, redirect
from django import forms
import random
import markdown2
from . import util

class NewPageForm(forms.Form):
    title = forms.CharField(label="Назва")
    content = forms.CharField(widget=forms.Textarea, label="Вміст")

def index(request):
    return render(request, "encyclopedia/all.html", {
        "page": "index",
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/all.html", {
            "page": "error",
            "message": "Сторінку не знайдено."
        })
    return render(request, "encyclopedia/all.html", {
        "page": "entry",
        "title": title,
        "content": markdown2.markdown(content)
    })
def search(request):
    query = request.GET.get("q")
    entries = util.list_entries()
    if query in entries:
        return redirect("entry", title=query)
    results = [entry for entry in entries if query.lower() in entry.lower()]
    return render(request, "encyclopedia/all.html", {
        "page": "search",
        "results": results,
        "query": query
    })
def new_page(request):
    if request.method == "POST":
        form = NewPageForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]
            if util.get_entry(title):
                return render(request, "encyclopedia/all.html", {
                    "page": "error",
                    "message": "Сторінка з такою назвою вже існує."
                })
            util.save_entry(title, content)
            return redirect("entry", title=title)
    else:
        form = NewPageForm()
    return render(request, "encyclopedia/all.html", {
        "page": "new",
        "form": form
    })
def edit(request, title):
    content = util.get_entry(title)
    if request.method == "POST":
        new_content = request.POST.get("content")
        util.save_entry(title, new_content)
        return redirect("entry", title=title)
    return render(request, "encyclopedia/all.html", {
        "page": "edit",
        "title": title,
        "content": content
    })

def random_page(request):
    entries = util.list_entries()
    title = random.choice(entries)
    return redirect("entry", title=title)