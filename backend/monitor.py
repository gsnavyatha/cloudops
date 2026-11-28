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

def check_service(service):
    start_time = time.perf_counter()

    try:
        response = httpx.get(service["url"], timeout=5)

        if response.status_code == 200:
            service["status"] = response.json()["status"]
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
async def monitor_services():
    while True:
        await asyncio.to_thread(check_all_services)
        print("Health check completed")
        await asyncio.sleep(10)

if __name__ == "__main__":
    print(check_all_services())