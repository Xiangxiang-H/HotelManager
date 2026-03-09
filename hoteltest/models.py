from django.db import connection

from django.db import models


class Account(models.Model):
    tele_num = models.CharField(primary_key=True, max_length=11)
    id_num = models.CharField(max_length=18)
    pass_word = models.CharField(max_length=1024)
    a_name = models.CharField(max_length=8)

    class Meta:
        verbose_name = '表1：用户账户'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'account'


class Bill(models.Model):
    b_id = models.CharField(primary_key=True, max_length=8)
    b_date = models.DateField()
    b_detail = models.CharField(max_length=1024)
    b_price = models.DecimalField(max_digits=9, decimal_places=2)

    class Meta:
        verbose_name = '表10：酒店流水'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'bill'


class BuyProduct(models.Model):
    b_id = models.CharField(primary_key=True, max_length=8)
    b_u = models.ForeignKey(Account, models.DO_NOTHING)
    b_info = models.CharField(max_length=100)
    b_price = models.DecimalField(max_digits=9, decimal_places=2)
    b_state = models.CharField(max_length=1)

    class Meta:
        verbose_name = '表4：商品订单'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'buy_product'


class Case(models.Model):
    c_id = models.CharField(primary_key=True, max_length=4)
    c_place = models.CharField(max_length=20)
    c_state = models.CharField(max_length=1)

    class Meta:
        verbose_name = '表5：寄存柜信息'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'case'


class Employ(models.Model):
    e_id = models.CharField(primary_key=True, max_length=4)
    e_duty = models.CharField(max_length=8, blank=True, null=True)
    e_salary = models.DecimalField(max_digits=9, decimal_places=2, blank=True, null=True)
    e_root = models.CharField(max_length=8, blank=True, null=True)

    class Meta:
        verbose_name = '表2：员工信息'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'employ'


class Entertain(models.Model):
    e_id = models.CharField(primary_key=True, max_length=4)
    e_name = models.CharField(max_length=8)
    e_place = models.CharField(max_length=20)
    e_price = models.DecimalField(max_digits=9, decimal_places=2)
    e_time = models.CharField(max_length=20)

    class Meta:
        verbose_name = '表9：娱乐设施'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'entertain'


class OrderRoom(models.Model):
    o_id = models.CharField(primary_key=True, max_length=8)
    o_r = models.ForeignKey('Room', models.DO_NOTHING)
    o_u = models.ForeignKey(Account, models.DO_NOTHING)
    o_intime = models.DateTimeField()
    o_outtime = models.DateTimeField()

    class Meta:
        verbose_name = '表8：房间订单'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'order_room'


class Product(models.Model):
    p_id = models.CharField(primary_key=True, max_length=4)
    p_name = models.CharField(max_length=20)
    p_price = models.DecimalField(max_digits=9, decimal_places=2)
    p_num = models.IntegerField(blank=True, null=True)

    class Meta:
        verbose_name = '表3：商品信息'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'product'



class Regist(models.Model):
    r = models.OneToOneField(Case, models.DO_NOTHING, primary_key=True)
    u = models.ForeignKey(Account, models.DO_NOTHING)
    r_time = models.DateTimeField()
    r_state = models.CharField(max_length=1)

    class Meta:
        verbose_name = '表6：物品寄存单'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'regist'


class Room(models.Model):
    r_id = models.CharField(primary_key=True, max_length=4)
    r_type = models.CharField(max_length=8)
    r_price = models.DecimalField(max_digits=9, decimal_places=2)
    r_in = models.CharField(max_length=1)
    r_clean = models.CharField(max_length=1)

    class Meta:
        verbose_name = '表7：房间信息'
        verbose_name_plural = verbose_name
        managed = True
        db_table = 'room'


class ViewProduct(models.Model):
    现货商品名称 = models.CharField(max_length=20,primary_key=True)
    价格 = models.DecimalField(max_digits=9, decimal_places=2)
    余量 = models.IntegerField(blank=True, null=True)

    class Meta:
        verbose_name = '视图1：商品余量'
        verbose_name_plural = verbose_name
        managed = False
        db_table = 'view_product'

class ViewRecord(models.Model):
    用户 = models.CharField(primary_key=True, max_length=11)
    商品 = models.CharField(max_length=20)
    商品价格 = models.DecimalField(max_digits=9, decimal_places=2)
    房间类型 = models.CharField(max_length=8)
    房间价格 = models.DecimalField(max_digits=9, decimal_places=2)

    class Meta:
        verbose_name = '视图3：用户消费状况'
        verbose_name_plural = verbose_name
        managed = False
        db_table = 'view_record'

class ViewRoom(models.Model):
    房间类型 = models.CharField(primary_key=True,max_length=8)
    房间余量 = models.IntegerField(blank=True, null=True)
    房间价格 = models.DecimalField(max_digits=9, decimal_places=2)

    class Meta:
        verbose_name = '视图2：房间余量'
        verbose_name_plural = verbose_name
        managed = False
        db_table = 'view_room'

class ViewRoomDetail(models.Model):
    房间号 = models.CharField(primary_key=True, max_length=8)
    房间类型 = models.CharField(max_length=8)
    入住时间 = models.DateTimeField()
    离店时间 = models.DateTimeField()
    入住用户 = models.CharField(max_length=11)

    class Meta:
        verbose_name = '视图4：每日入住状况'
        verbose_name_plural = verbose_name
        managed = False
        db_table = 'view_roomdetail'

class AuditLog(models.Model):
    log_id = models.IntegerField(primary_key=True,blank=True)
    user_name = models.CharField(max_length=50)
    operation = models.CharField(max_length=50)
    operation_time = models.DateTimeField()
    details = models.TextField()

    class Meta:
        verbose_name = '审计日志'
        verbose_name_plural = verbose_name
        managed = False
        db_table = 'audit_log'

