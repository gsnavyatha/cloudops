#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 17:56:48 2026

@author: gsnavyatha
"""

import httpx
import time
from services import services
import asyncio
from database import save_health_check, update_incident
import psycopg

def check_service(service):
    start_time = time.perf_counter()

    try:
        response = httpx.get(service["url"], timeout=5)

        if response.status_code == 200:
            payload = response.json()
            status = payload.get("status") if isinstance(payload, dict) else None
            service["status"] = (
                status if status in ("healthy", "unhealthy") else "unhealthy"
            )
        else:
            service["status"] = "unhealthy"

    except (httpx.RequestError, ValueError, KeyError):
        service["status"] = "unhealthy"

    end_time = time.perf_counter()

    service["latency_ms"] = round(
        (end_time - start_time) * 1000, 2
    )

    return service


def check_all_services():
    for service in services:
        check_service(service)

    return services


def record_health_checks():
    for service in check_all_services():
        try:
            save_health_check(service)
            update_incident(service)

        except psycopg.Error as error:
            print("Database error:", error)


async def monitor_services():
    while True:
        await asyncio.to_thread(record_health_checks)
        print("Health checks recorded")
        await asyncio.sleep(10)

if __name__ == "__main__":
    print(check_all_services())