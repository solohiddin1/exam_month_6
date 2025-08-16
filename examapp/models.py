from django.db import models

# Create your models here.


class Viloyat(models.Model):
    title = models.CharField()
    hokimi = models.CharField()
    aholi_soni = models.PositiveIntegerField()

    def __str__(self):
        return self.title

class Tuman(models.Model):
    title = models.CharField()
    hokimi = models.CharField()
    aholi_soni = models.PositiveIntegerField()
    viloyati = models.ForeignKey(Viloyat,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title


class Qishloq(models.Model):
    title = models.CharField()
    manzili = models.CharField()
    aholi_soni = models.PositiveIntegerField()
    mahallalar_soni = models.PositiveIntegerField()
    tuman = models.ForeignKey(Tuman,on_delete=models.CASCADE)

    def __str__(self):
        return self.title


"""
Viloyat modeli

title
hokimi
aholi_soni


Tuman

title
hokimi
viloyati
aholi_soni
viloyat = foreign_key


qishloq

title
manzili
aholi_soni
mahallalar_soni
tuman = foreign_key



1 :  3 ta viloyat 3 ta dan tuman 3 ta dan qishloq


1 savol 
har bir viloyatdagi tumanlar soni

2 savol
har bir viloyatdagi qishloqlar soni

3 savol
har bir viloyatdagi 5 tadan kop mahallasi bolgan qishloqlar soni 


4 savol
har bir tumandagi aholisi 1000 tadan kop bolgan qishloqlar soni

5 savol
har bir viloyatdagi aholisi 5000 tadan kop bolgan qishloqlar soni


6 savol
har bir viloyatning eng kop aholisi bolgan qishloq

"""