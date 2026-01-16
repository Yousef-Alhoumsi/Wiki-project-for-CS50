from django.shortcuts import render, redirect
import random
from . import util
import markdown


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def randomPage(request):
    entries = util.list_entries()
    random_name = random.choice(entries)
    content = util.get_entry(random_name)
    html_content =  markdown.markdown(content)
    return render (request, "encyclopedia/random.html", {
        "title": random_name,
        "content": html_content
        })
def entry(request,title):
    content = util.get_entry(title)
    html_content =  markdown.markdown(content)
    return render(request, "encyclopedia/entry.html", {
        "content": html_content
    })


def search(request):
    query = request.GET.get("q")
    entries = util.list_entries()
    resutls = []
    for entry in entries:
        if entry == query:
            content = util.get_entry(entry)
            html_content = markdown.markdown(content)
            csgo = "csgo"
            return render(request, "encyclopedia/entry.html", {
                "content": html_content,
                "csgo": csgo
            })
        elif query.lower() in entry.lower():
            resutls.append(entry)
    if len(resutls) != 0:        
        return render(request, "encyclopedia/entry.html", {
            "results" : resutls
        })
    
    return render (request, "encyclopedia/entry.html", {
        "noResult": "No result has been found -_-"
    } )

def new(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/newPage.html", {
              "error": f"{title} is already there"
            } )
        util.save_entry(title=title, content=content)

        return redirect("encyclopedia:entry", title=title)

    return render(request, "encyclopedia/newPage.html")

    







