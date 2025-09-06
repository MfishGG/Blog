from django.db import models

# Create your models here.
from django.db.models import *
from datetime import date


class User(models.Model):
    id = AutoField(primary_key=True)
    username = CharField(verbose_name='用户名', max_length=128, blank=False)
    passwd = CharField(verbose_name='密码', max_length=128, blank=False)
    phonenm = CharField(verbose_name='手机号', max_length=128, default='')
    e_mail = EmailField(verbose_name='邮箱', max_length=128, default='')
    # photo = admin_icon = models.ImageField(upload_to="icons", height_field=75, width_field=75)
    creat_time = DateTimeField(verbose_name='密码', default=date.today)

    def __str__(self):
        return self.username

    class meta:
        '''
        abstract：将abstract设置为True后，CommonInfo无法作为一个普通的Django模型，而是作为一个抽象基类存在，
        是为了继承，将该基类定义为抽象类，即不必生成数据库表单，只作为一个可以继承的基类，把一些子类必须的代码放在基类，
        利于公用信息的分解，避免重复编码。
        db_table：用来指定model对应的数据库中的表名，建议的格式为“this_is_table_name”,即小写加下划线的格式。
        若不指定也可以，Django会自动生成相应的表名，最好自己指定。
        ordering：按照指定字段顺序进行数据库的排序操作，可以指定任意的表单名称或内容，数据库生成之后就会按照指定的列进行排序。
        ordering是个列表的表现形式，说明是可以接其他字段的，比如ordering=['-date','name'],则表示先按date进行降序排列，
        再按名字进行升序排列。
        '''
        abstract = True
        db_table = 'blog_user'
        ordering = ['-creat_time']
