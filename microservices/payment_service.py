#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 17:50:24 2026

@author: gsnavyatha
"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {
        "service": "Payment Service",
        "status": "healthy"
    }