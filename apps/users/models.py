from django.db import models

class Person(models.Model):
    full_name = models.CharField(max_length=255)
    birth_date = models.DateField()
    gender = models.CharField(max_length=10)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Person"
        verbose_name_plural = "People"
