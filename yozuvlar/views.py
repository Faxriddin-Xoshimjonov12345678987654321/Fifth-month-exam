from django.shortcuts import render

from yozuvlar.models import Author


def author_page(request):
    authors = Author.objects.all()

    return render(
        request=request, 
        template_name="authors_page.html",
        context={"authors": authors}
    )
