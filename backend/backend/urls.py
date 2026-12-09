from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

from apps.events.api.urls import urlpatterns as api_urlpatterns

admin.site.site_header = "Social event"
admin.site.site_title = "Social event"
admin.site.index_title = "Welcome to Social event Admin Portal"


# It's for testing Sentry
def trigger_error(request):
    division_by_zero = 1 / 0


basic = [
    path("admin/", admin.site.urls),
]

api_spec = [
    path(
        "api/schema/", SpectacularAPIView.as_view(), name="schema"
    ),  # 1. Downloadable Schema endpoint (YAML/JSON)
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),  # 2. Interactive Swagger UI
    path(
        "api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"
    ),  # 3. Alternative Redoc UI (great for reading documentation)
]

events = [
    path("events/", include("apps.events.urls")),
    path("accounts/", include("apps.accounts.urls")),
    path("", RedirectView.as_view(url="/events/", permanent=True)),
    path("__debug__/", include("debug_toolbar.urls")),
    path('sentry-debug/', trigger_error),

]

urlpatterns = basic + events + api_spec +api_urlpatterns

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)