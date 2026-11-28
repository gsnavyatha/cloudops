#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 19:08:02 2026

@author: gsnavyatha
"""

import os
from fastapi import FastAPI

app = FastAPI()

service_name = os.getenv("SERVICE_NAME", "Generic Service")


@app.get("/health")
def health_check():
    return {
        "service": service_name,
        "status": "healthy"
    }