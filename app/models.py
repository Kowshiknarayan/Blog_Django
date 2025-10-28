from django.db import models
# DB:
# 1. title - 100char
# 2. story - textfield
# 3. review - textfield
# 4. rating - decimalfield(max_digits-2,decimal_places-1)
# 5. released_on - datefield
# 6. reviewed_on - datefield
# 7. poster - image

# Comment:
# 1. user - 20 char
# 2. Comment - textfield
# 3. Comment_date - datetimefield
# 4. User_rating - decimalfield
# 5. movie - foreignkey

class MovieModel(models.Model):
    title= models.CharField(max_length=100)
    story=models.TextField()
    review=models.TextField()
    rating=models.DecimalField(max_digits=2,decimal_places=1)
    released_on=models.DateField()
    reviewed_on=models.DateField()
    poster=models.ImageField(upload_to='movies')

    def __str__(self):
        return self.title

class CommentModel(models.Model):
    user=models.CharField(max_length=20)
    comment=models.TextField()
    comment_date=models.DateTimeField(auto_now=True)
    user_rating=models.DecimalField(max_digits=2,decimal_places=1)
    movie=models.ForeignKey(MovieModel,on_delete=models.CASCADE)

    def __str__(self):
        return self.user