#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 17:54:43 2026

@author: gsnavyatha
"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {
        "service": "Order Service",
        "status": "healthy"
    }