#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 17:43:26 2026

@author: gsnavyatha
"""

from services import services

def calculate_metrics():
    total_services = len(services)
    healthy_services = 0
    unhealthy_services = 0
    total_latency = 0

    for service in services:
        if service["status"] == "healthy":
            healthy_services += 1
        else:
            unhealthy_services += 1

        total_latency += service["latency_ms"]

    average_latency = 0
    health_percentage = 0

    if total_services > 0:
        average_latency = total_latency / total_services
        health_percentage = (healthy_services / total_services) * 100

    return {
        "total_services": total_services,
        "healthy_services": healthy_services,
        "unhealthy_services": unhealthy_services,
        "average_latency_ms": round(average_latency, 2),
        "health_percentage": round(health_percentage, 2)
    }
