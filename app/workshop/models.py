from django.db import models
from django.utils import timezone
from uuid import uuid4
# ====================================================================
# ====================================================================
# ====================================================================
class WorkshopStatus(models.Model):
    code = models.PositiveSmallIntegerField(primary_key=True, verbose_name="کد وضعیت")
    title = models.TextField(verbose_name="نام وضعیت", max_length=128, blank=False, null=False)

    def __str__(self):
        return f"{self.title}"
    
    class Meta:
        verbose_name = "وضعیت کارگاه"
        verbose_name_plural = "وضعیت کارگاه ها"
        db_table = "T_WorkshopStatus"
# ====================================================================
# ====================================================================
# ====================================================================
def uploadImagePath(instance, name):
    name = f"{uuid4()}_{name}"
    return f"image/workshop/{name}"

class Workshop(models.Model):
    title = models.TextField(verbose_name="عنوان کارگاه", max_length=128, blank=False, null=False)
    image = models.ImageField(upload_to=uploadImagePath, verbose_name="تصویر", max_length=64)
    dateTime = models.DateTimeField(verbose_name="تاریخ و زمان برگزاری")
    place = models.TextField(verbose_name="مکان کارگاه", max_length=128, blank=False, null=False)
    teacher = models.TextField(verbose_name="مدرس", max_length=128, blank=False, null=False)
    information = models.TextField(verbose_name="اطلاعات", max_length=128, blank=False, null=False)
    registration = models.TextField(verbose_name="شرایط ثبت نام", max_length=128, blank=False, null=False)
    report = models.TextField(default="", verbose_name="گزارش کار", max_length=128, blank=True, null=True)
    seen = models.IntegerField(default=0, verbose_name="تعداد بازدید", blank=True, null=True)
    registerDate = models.DateTimeField(default=timezone.now, verbose_name="تاریخ ثبت")
    isActive = models.BooleanField(default=False, verbose_name="فعال بودن")
    status = models.ForeignKey(WorkshopStatus, on_delete=models.CASCADE, verbose_name="وضعیت کارگاه")

    def __str__(self):
        return f"{self.title}"
    
    class Meta:
        verbose_name = "کارگاه"
        verbose_name_plural = "کارگاه ها"
        db_table = "T_Workshop"
# ====================================================================
# ====================================================================
# ====================================================================
def uploadImageGalleryPath(instance, name):
    name = f"{uuid4()}_{name}.jpg"
    return f"image/workshop/report/{instance.workshop.title}/{name}"

class WorkshopGallery(models.Model):
    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE, verbose_name="کارگاه")
    image = models.ImageField(upload_to=uploadImageGalleryPath, verbose_name="تصویر", max_length=64)

    def __str__(self):
        return f"{self.workshop}"
    
    class Meta:
        verbose_name = "گالری کارگاه"
        verbose_name_plural = "گالری کارگاه ها"
        db_table = "T_WorkshopGallery"
