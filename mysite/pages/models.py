from django.db import models

# Create your models here.
class Category(models.Model):
    title = models.CharField(max_length=200, verbose_name='Категория')
    is_active = models.BooleanField(default=True, verbose_name='Состояние')

    class Meta:
        verbose_name = ("Категория")
        verbose_name_plural = ("Категории")

    def __str__(self):
        return self.title

    # def get_absolute_url(self):
    #     return reverse("Category_detail", kwargs={"pk": self.pk})


class Stack(models.Model):
    name = models.CharField(max_length=100, verbose_name='Названия стека', unique=True)
    

    class Meta:
        verbose_name = ("Стек")
        verbose_name_plural = ("Стеки")

    def __str__(self):
        return self.name




class Portfolio(models.Model):
    project_name = models.CharField(max_length=200, verbose_name='Нозвания проекта')
    description = models.TextField(blank=True, verbose_name='О проекте')
    image = models.ImageField(upload_to='photos/', blank=True, null=True, verbose_name='Фото проекта')
    github_link = models.URLField(max_length=500, blank=True, verbose_name='Github')
    demo_link = models.URLField(max_length=500, blank=True, verbose_name='URL адрес проекта')
    create_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')
    update_at = models.DateTimeField(auto_now=True, verbose_name='Изменено')
    stacks = models.ManyToManyField(Stack, verbose_name='Стеки')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категории')

    class Meta:
        verbose_name = ("Портфолия")
        verbose_name_plural = ("Портфолии")

    def __str__(self):
        return self.project_name

