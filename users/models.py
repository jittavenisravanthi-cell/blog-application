from django.db import models
from django.contrib.auth.models import User
from PIL import Image
from django.utils.translation import gettext_lazy as _

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name=_('user'))
    image = models.ImageField(_('image'), default='default.jpg', upload_to='profile_pics')
    bio = models.TextField(_('bio'), max_length=500, blank=True)

    def __str__(self):
        return f'{self.user.username} Profile'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        import os
        if self.image and os.path.exists(self.image.path):
            try:
                img = Image.open(self.image.path)

                if img.height > 300 or img.width > 300:
                    output_size = (300, 300)
                    img.thumbnail(output_size)
                    img.save(self.image.path)
            except Exception as e:
                print(f"Error processing image: {e}")
# from PIL import Image
# import os

# def save(self, *args, **kwargs):
#     super().save(*args, **kwargs)

#     if self.image and os.path.exists(self.image.path):
#         img = Image.open(self.image.path)

#         if img.height > 300 or img.width > 300:
#             output_size = (300, 300)
#             img.thumbnail(output_size)
#             img.save(self.image.path)
