from django.contrib import admin
from .models import (
    Tournaments,
    NewsPost,
    Resources,
    Contact,
    CoachProfile,
    Teams,
    Players,
    TournamentRegistration,
)

# Register your models here.
admin.site.register(Tournaments)
admin.site.register(NewsPost)
admin.site.register(Resources)
admin.site.register(Contact)
admin.site.register(CoachProfile)
admin.site.register(Teams)
admin.site.register(Players)
admin.site.register(TournamentRegistration)
