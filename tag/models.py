from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey


# Create your models here.
class Tag(models.Model):
    label = models.CharField(max_length=255)
    
    
<<<<<<< HEAD
=======
class Meta:
    ordering = ['label']
    
    
>>>>>>> 906d05f9383b1729838352dfde8c3b78791072ec
class TaggedItem(models.Model):
    # What tag applied to what object
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)
    # Type(prodect, video, article)
    # ID of the object
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    # GenericForeignKey('content_type', 'object_id')
    content_object = GenericForeignKey('content_type', 'object_id')
    
