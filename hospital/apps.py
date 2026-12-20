from django.apps import AppConfig


class HospitalConfig(AppConfig):
    name = 'hospital'

    # BONUS: connect the signals (hospital/signals.py) when the app is ready
    def ready(self):
        from . import signals  # noqa: F401
