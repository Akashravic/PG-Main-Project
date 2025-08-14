from django.http import JsonResponse
from django.db.models import Count
import json


def recomendation(request):
    print(request)
    try:
        lid = request.POST['lid']
        uid = User.objects.get(LOGIN__id=lid)
        print("uid", uid.id)

        # Fetch feedback related to the user
        r = Restuarent_feedback.objects.filter(USER_id=uid.id)
        print(r)

        # Count occurrences of different aspects
        item_counts = r.values('aspect').annotate(count=Count('aspect')).order_by('-count')
        max_count_item = item_counts.first()  # Get the aspect with the highest count

        # Extract the aspect and count
        aspect = max_count_item['aspect']
        count = max_count_item['count']
        aspect_str = str(aspect)
        count_str = str(count)
        print("Aspects", aspect_str, count_str)

        other_pro = []
        oz = Restuarent_feedback.objects.filter(aspect=aspect_str, rating__gte=3).exclude(USER__LOGIN__id=lid)
        print("oz:", oz)

        for k in oz:
            if k.RESTUARENT.id not in other_pro:  # Avoid duplicates
                other_pro.append(k.RESTUARENT.id)






        data = []
        for p in other_pro:
            ot = Restuarent.objects.get(id=p)
            row = {'name': ot.name,
                   'place': ot.place,
                   'phone': ot.phone,
                   'pin': ot.pin,
                   'email': ot.email,
                   'latitude': ot.latitude,
                   'longitude': ot.longitude,
                   'id': ot.id,

                   }
            data.append(row)

        # Return the response as a JsonResponse
        return JsonResponse({"status": "ok", 'data': data})

    except Exception as e:
        print("Error:", e)
        return JsonResponse({'status': 'invalid', 'error': str(e)})