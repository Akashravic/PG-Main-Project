from django.db import models

# Create your models here.
class login_table(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

class officer_table(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    phone=models.BigIntegerField()
    post=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    pin=models.IntegerField()
    image=models.FileField()

class user_table(models.Model):
    LOGIN=models.ForeignKey(login_table, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    phone=models.BigIntegerField()
    place=models.CharField(max_length=100)
    pin=models.IntegerField()
    image=models.FileField()

class complaint_table(models.Model):
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    date=models.DateField()
    reply=models.CharField(max_length=100)

class feedback_table(models.Model):
    feedback=models.CharField(max_length=100)
    rating=models.FloatField()
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    date=models.DateField()




class dailyreport_table(models.Model):
    report=models.CharField(max_length=100)
    date=models.DateField()
    OFFICER=models.ForeignKey(officer_table, on_delete=models.CASCADE)


class report_table(models.Model):
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    report=models.CharField(max_length=100)
    OFFICER=models.ForeignKey(officer_table, on_delete=models.CASCADE)
    date=models.DateField()

class chat_table(models.Model):
    FROMID=models.ForeignKey(login_table,on_delete=models.CASCADE,related_name='fromid')
    TOID=models.ForeignKey(login_table,on_delete=models.CASCADE,related_name='toid')
    message=models.CharField(max_length=100)
    date=models.DateField()

class case_table(models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    case = models.CharField(max_length=500)
    file = models.FileField()
    type = models.CharField(max_length=100)
    riskscore = models.FloatField()
    date = models.DateField()

class assign_table(models.Model):
    CASE = models.ForeignKey(case_table, on_delete=models.CASCADE, unique=True)
    OFFICER=models.ForeignKey(officer_table, on_delete=models.CASCADE)
    # work=models.CharField(max_length=100)
    date=models.DateField()
    status=models.CharField(max_length=100)