from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва кафедри")
    head = models.CharField(max_length=100, verbose_name="Завідувач кафедри")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Кафедра"
        verbose_name_plural = "Кафедри"


class Teacher(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ім'я")
    position = models.CharField(max_length=100, verbose_name="Посада")
    degree = models.CharField(max_length=100, verbose_name="Науковий ступінь")
    department = models.ForeignKey(
        Department, on_delete=models.CASCADE, verbose_name="Кафедра"
    )

    def __str__(self):
        return f"{self.name} ({self.position})"

    class Meta:
        verbose_name = "Викладач"
        verbose_name_plural = "Викладачі"


class Program(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва спеціальності")
    code = models.CharField(max_length=20, verbose_name="Код спеціальності")
    description_short = models.TextField(verbose_name="Короткий опис (для списку)")
    description_full = models.TextField(verbose_name="Повний опис")
    coordinator_name = models.CharField(
        max_length=100, verbose_name="Ім'я координатора"
    )
    coordinator_contact = models.CharField(
        max_length=200, verbose_name="Контакт координатора"
    )
    disciplines = models.TextField(
        verbose_name="Список дисциплін",
        help_text="Перелічіть дисципліни через кому або з нового рядка.",
    )
    department = models.ForeignKey(
        Department, on_delete=models.CASCADE, verbose_name="Випускова кафедра"
    )

    def __str__(self):
        return self.name

    def get_short_description(self):
        return " ".join(self.description_short.split()[:50]) + "..."

    class Meta:
        verbose_name = "Спеціальність"
        verbose_name_plural = "Спеціальності"


class HomePageContent(models.Model):
    title = models.CharField(
        max_length=200, default="Факультет інформатики", verbose_name="Заголовок"
    )
    main_text = models.TextField(verbose_name="Основний текст")

    def __str__(self):
        return "Контент головної сторінки"

    class Meta:
        verbose_name = "Контент головної сторінки"
        verbose_name_plural = "Контент головної сторінки"
