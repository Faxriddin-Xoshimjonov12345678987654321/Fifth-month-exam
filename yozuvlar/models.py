from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ismi")
    bio = models.TextField(verbose_name="Tarjima hol")
    birth_date = models.DateField(verbose_name="Tug'ilgan sana ")

    def __str__(self):
        return self.name if len(self.name) <=50 else f"{self.name[:50]} ..."

    class Meta:
        ordering = ["name"]
        verbose_name = "Muallif"
        verbose_name_plural = "Mualliflar"

class Record(models.Model):
    title =models.CharField(max_length=200, verbose_name="Sarlavha")     
    content =models.TextField(null=True, blank=True, verbose_name="Matn")
    created_at =models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    mood_time = models.TimeField(auto_created=False, verbose_name="Kayfiyat vaqti")
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Yozuv"
        verbose_name_plural = "Yozuvlar"
        
