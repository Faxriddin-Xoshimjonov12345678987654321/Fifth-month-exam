from django.shortcuts import render

from yozuvlar.models import Author, Record


def author_page(request):
    authors = Author.objects.all()

    return render(
        request=request, 
        template_name="yozuvlar/authors_page.html",
        context={"authors": authors}
    )

def record_page(request):
    records = Record.objects.all()

    return render(
        request=request,
        template_name="yozuvlar/records_page.html",
        context={'records': records}
    )