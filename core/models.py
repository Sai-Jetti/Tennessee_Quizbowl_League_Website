from django.db import models
from django.contrib.auth.models import User
# Create your models here.

# Tournaments DB
class Tournaments(models.Model):
    tournament_name = models.CharField(max_length=200)
    tournament_date = models.DateField()
    tournament_location = models.CharField(max_length=200)
    
    class Division(models.TextChoices):
        HIGH_SCHOOL = 'HS', 'High School'
        MIDDLE_SCHOOL = 'MS', 'Middle School'
        OPEN = 'OPEN', 'Open'
    tournament_division = models.CharField(max_length=30, choices=Division.choices)

    tournament_format = models.CharField(max_length=200, blank=True)
    tournament_registration_deadline = models.DateField(null=True, blank=True)
    tournament_max_teams = models.PositiveIntegerField(null=True, blank=True)
    tournament_entry_fee = models.CharField(max_length=50, blank=True)
    tournament_description = models.CharField(max_length=350, blank=True)

    class Status(models.TextChoices):
        OPEN = 'Open'
        CLOSED = 'Closed'
        COMPLETED = 'Completed'
    tournament_status = models.CharField(max_length=30, choices=Status.choices, default=Status.OPEN)

    def __str__(self):
        return self.tournament_name

# News Post DB
class NewsPost(models.Model):
    news_title = models.CharField(max_length=200)
    news_summary = models.CharField(max_length=350, blank=True)
    news_content = models.TextField()
    news_published_time = models.DateTimeField(auto_now_add=True)
    news_published = models.BooleanField(default=False)

    def __str__(self):
        return self.news_title

# Resourses DB
class Resources(models.Model):
    resources_title = models.CharField(max_length=200)
    resources_description = models.TextField()
    resource_url = models.URLField(blank=True)

    class Category(models.TextChoices):
        PRACTICE = 'Practice & Study'
        COMMUNITY = 'Community & Forums'
        TOURNAMENTS = 'Tournaments & Rankings'
    resources_category = models.CharField(max_length=150, choices=Category.choices)

    def __str__(self):
        return self.resources_title

# ContactUS DB
class Contact(models.Model):
    contact_name = models.CharField(max_length=200)
    contact_email = models.EmailField()  
    contact_subject = models.CharField(max_length=250)
    contact_message = models.TextField()
    contact_submission_time = models.DateTimeField(auto_now_add=True)
    contact_resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.contact_name} — {self.contact_subject}"

# Coach Profile DB
class CoachProfile(models.Model):
    profile_user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_school_name = models.CharField(max_length=200)
    profile_city = models.CharField(max_length=200, blank=True)
    profile_phone = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.profile_user.username} ({self.profile_school_name})"

# Team Creation DB
class Teams(models.Model):
    team_coach = models.ForeignKey(User, on_delete=models.CASCADE, related_name='teams')
    team_name = models.CharField(max_length=200)

    class Division_teams(models.TextChoices):
        HIGH_SCHOOL = 'HS', 'High School'
        MIDDLE_SCHOOL = 'MS', 'Middle School'
        OPEN = 'OPEN', 'Open'
    teams_division = models.CharField(max_length=30, choices=Division_teams.choices)
    team_created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.team_name

# Players DB
class Players(models.Model):
    player_team = models.ForeignKey(Teams, on_delete=models.CASCADE, related_name='players')
    player_name = models.CharField(max_length=200)
    player_grade = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.player_name} ({self.player_team.team_name})"

# Tournament Registration DB
class TournamentRegistration(models.Model):
    registration_tournament = models.ForeignKey(Tournaments, on_delete=models.CASCADE, related_name='registrations')
    registration_team = models.ForeignKey(Teams, on_delete=models.CASCADE, related_name='registrations')
    registration_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tournament_registrations')

    class Registration_Status(models.TextChoices):
        PENDING = 'Pending'
        CONFIRMED = 'Confirmed'
        WAITLISTED = 'Waitlisted'
        CANCELLED = 'Cancelled'
    registration_status = models.CharField(max_length=75, choices=Registration_Status.choices, default=Registration_Status.PENDING) 

    registration_notes = models.TextField(blank=True)
    registration_submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('registration_tournament', 'registration_team')

    def __str__(self):
        return f"{self.registration_team.team_name} → {self.registration_tournament.tournament_name}"


    

