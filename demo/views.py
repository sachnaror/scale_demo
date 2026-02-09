import time
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Investor, PerformanceLog
from demo.services.seed_service import seed_investors


# -------------------------
# Utility: server-side timing
# -------------------------
def measure(fn):
    def wrapper(*args, **kwargs):
        start = time.time()
        result, rows = fn(*args, **kwargs)
        duration = round(time.time() - start, 4)
        return result, rows, duration
    return wrapper


# -------------------------
# Main Dashboard Page
# -------------------------
def dashboard(request):
    """
    Single-page UI:
    - Left: actions (no pagination, pagination, search, bulk)
    - Right: live performance logs
    """
    return render(request, "demo/dashboard.html")


# -------------------------
# ❌ No Pagination (BAD CASE)
# -------------------------
@measure
def fetch_all_investors():
    qs = list(Investor.objects.all().values())
    return qs, len(qs)


def api_no_pagination(request):
    data, rows, server_time = fetch_all_investors()

    PerformanceLog.objects.create(
        action_type="no_pagination",
        description="Unbounded fetch of all rows",
        rows_affected=rows,
        server_time=server_time,
    )

    return JsonResponse({
        "rows": data[:200],  # limit UI render, still proves backend issue
        "server_time": server_time,
        "reason": "All rows fetched in one request (no pagination)",
    })


# -------------------------
# ✅ Pagination (GOOD CASE)
# -------------------------
@measure
def fetch_paginated_investors():
    qs = Investor.objects.all()
    total = qs.count()
    data = list(qs[:50].values())
    return data, total


def api_pagination(request):
    qs = Investor.objects.all()
    total = qs.count()

    data = list(qs.values("name")[:50])

    return JsonResponse({
        "rows": data,
        "total": total,
        "server_time": 0,
        "reason": f"Showing 50 of {total} rows",
    })




# -------------------------
# 🔍 Search (UNBOUNDED)
# -------------------------
@measure
def search_investors(query):
    qs = list(
        Investor.objects.filter(name__icontains=query).values()
    )
    return qs, len(qs)


def api_search(request):
    query = request.GET.get("q", "").strip()

    if not query:
        return JsonResponse({
            "rows": [],
            "server_time": 0,
            "reason": "Empty search query",
        })

    data, rows, server_time = search_investors(query)

    PerformanceLog.objects.create(
        action_type="search",
        description="Search without index or pagination",
        rows_affected=rows,
        server_time=server_time,
    )

    return JsonResponse({
        "rows": data[:50],
        "server_time": server_time,
        "reason": "Full table scan (icontains, no index)",
    })


# -------------------------
# 🧨 Bulk Delete (BAD CASE)
# -------------------------
@measure
def bulk_delete_investors(limit):
    qs = Investor.objects.all()[:limit]
    count = qs.count()
    qs.delete()
    return "deleted", count


@csrf_exempt
def api_bulk_delete(request):
    limit = int(request.POST.get("limit", 500))

    _, rows, server_time = bulk_delete_investors(limit)

    PerformanceLog.objects.create(
        action_type="bulk_delete",
        description="Bulk delete without batching",
        rows_affected=rows,
        server_time=server_time,
    )

    return JsonResponse({
        "rows": rows,
        "server_time": server_time,
        "reason": "Large synchronous delete (no batching / async)",
    })


# -------------------------
# 📊 Performance Dashboard API
# -------------------------
def api_performance(request):
    logs = PerformanceLog.objects.order_by("-created_at")[:30]

    return JsonResponse(
        list(
            logs.values(
                "action_type",
                "rows_affected",
                "server_time",
                "description",
                "created_at",
            )
        ),
        safe=False,
    )


import random
import string
from django.db import transaction
from .models import DatasetState

def generate_name():
    return "".join(random.choices(string.ascii_letters, k=8))

@transaction.atomic
def seed_investors(count):
    Investor.objects.all().delete()
    bulk = [
        Investor(
            name=generate_name(),
            email="test@mail.com",
            amount=random.uniform(1000, 50000),
        )
        for _ in range(count)
    ]
    Investor.objects.bulk_create(bulk, batch_size=5000)


from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def api_seed_dataset(request):
    size = int(request.POST.get("size", 300))

    if size not in (300, 3000, 300000):
        return JsonResponse({"error": "Invalid size"}, status=400)

    start = time.time()
    seed_investors(size)
    duration = round(time.time() - start, 2)

    return JsonResponse({
        "message": f"Dataset seeded with {size} rows",
        "rows": size,
        "time": duration,
    })


def api_dataset_status(request):
    state = DatasetState.objects.first()
    return JsonResponse({
        "active_size": state.active_size if state else 300
    })
