from django.http import JsonResponse
from datetime import datetime, timedelta, timezone
import random

def maneuver_api(request):
    # Example satellite names
    # satellites = ["INSAT-3DR", "GSAT-7A", "Cartosat-3", "RISAT-2BR1", "IRNSS-1I"]
    satellites = ["INSAT-3DR", "GSAT-7A"]

    today = datetime.now(timezone.utc)
    week_schedule = []

    for day_offset in range(7):
        date = today + timedelta(days=day_offset)
        day_entry = {
            "date_utc": date.strftime("%Y-%m-%d"),
            "day": date.strftime("%A"),
            "maneuvers": []
        }

        for sat in satellites:
            # Generate dummy maneuver times randomly between 00:00–23:00 UTC
            random_hour = random.randint(0, 23)
            random_minute = random.randint(0, 59)
            maneuver_time = datetime(
                date.year, date.month, date.day,
                random_hour, random_minute, tzinfo=timezone.utc
            )
            day_entry["maneuvers"].append({
                "satellite_name": sat,
                "maneuver_datetime_utc": maneuver_time.strftime("%Y-%m-%dT%H:%M:%SZ")
            })

        week_schedule.append(day_entry)

    return JsonResponse({"week_schedule": week_schedule})
