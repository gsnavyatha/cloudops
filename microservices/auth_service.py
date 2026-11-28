#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 17:52:15 2026

@author: gsnavyatha
"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {
        "service": "Authentication Service",
        "status": "healthy"
    }