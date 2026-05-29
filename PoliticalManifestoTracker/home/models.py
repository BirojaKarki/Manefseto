from django.db import models

# ----------------- CHOICES -----------------
STATUS_CHOICES = [
    ('Not Started', 'Not Started'),
    ('In Progress', 'In Progress'),
    ('Completed', 'Completed'),
]

CATEGORY_CHOICES = [
    ('Regional', 'Regional'),
    ('National', 'National'),
]

# ----------------- REPRESENTATIVE -----------------
class Representative(models.Model):
    name = models.CharField(max_length=255)
   # profile = models.TextField(blank=True, null=True)  # description about the person
    profile_image = models.ImageField(upload_to='representatives/', blank=True, null=True)
    
    division_of_labor = models.CharField(max_length=255, blank=True, null=True)
    district = models.CharField(max_length=255, blank=True, null=True)
    term_duration = models.CharField(max_length=100, blank=True, null=True)
    social_facebook = models.URLField(blank=True, null=True)
    social_instagram = models.URLField(blank=True, null=True)
    social_twitter = models.URLField(blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, blank=True, null=True)
    party_name = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.party_name})"

# ----------------- MANIFESTO -----------------
class Manifesto(models.Model):
    representative = models.ForeignKey(Representative, on_delete=models.CASCADE, related_name='manifestos',null=True,        # allow empty
        blank=True        # allow empty in admin form
    )
    title = models.CharField(max_length=255)
    subheading = models.TextField(blank=True, null=True)
    details = models.TextField(default="No details  provided")
    progress = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Not Started')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.representative:
            return f"{self.title} ({self.representative.name})"
        return f"{self.title} (National Plan)"