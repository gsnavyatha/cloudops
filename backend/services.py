#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 17:30:41 2026

@author: gsnavyatha
"""

services = [
    {
        "id": 1,
        "name": "Payment Service",
        "url": "http://127.0.0.1:8001/health",
        "status": "unknown",
        "latency_ms": 0
    },
    {
        "id": 2,
        "name": "Authentication Service",
        "url": "http://127.0.0.1:8002/health",
        "status": "unknown",
        "latency_ms": 0
    },
    {
        "id": 3,
        "name": "Order Service",
        "url": "http://127.0.0.1:8003/health",
        "status": "unknown",
        "latency_ms": 0
    }
]