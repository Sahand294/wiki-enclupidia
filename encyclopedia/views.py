from django.shortcuts import render, redirect

from . import util
import markdown2

def index(request):
    if request.method == "POST":
        q = request.POST["q"]
        entries = util.list_entries()
        for i in entries:
            if q == i:
                return redirect("entry", title=q)
        results = [entry for entry in entries if q.lower() in entry.lower()]
        return render(request, "encyclopedia/index.html", {
            "entries": results
        })
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })
def random(request):
    import random
    entries = util.list_entries()
    return redirect("entry", title=random.choice(entries))
def entry(request,title):
    if not util.get_entry(title):
        return redirect("index")
    return render(request, "encyclopedia/content.html", {
        "content": markdown2.markdown(util.get_entry(title)),'title':title
    })

def edit(request,title):
    if request.method == "POST":
        content = request.POST["content"]
        util.save_entry(title, content)
        return redirect("entry", title=title)
    return render(request, "encyclopedia/create_edit.html", {
        "content": util.get_entry(title),'title':title
    })
def create(request):
    if request.method == "POST":
        title = request.POST["title"]
        content = request.POST["content"]
        entries = util.list_entries()
        if title in entries:
            return render(request, "encyclopedia/create_edit.html", {
                "content": util.get_entry(title),'title':title,'error':'title already exists'
            })

        util.save_entry(title, content)
        return redirect("entry", title=title)
    return render(request, "encyclopedia/create_edit.html")
