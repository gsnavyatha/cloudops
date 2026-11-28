#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 00:32:28 2026

@author: gsnavyatha
"""
from metrics import calculate_metrics
from fastapi import FastAPI, HTTPException
from services import services
from monitor import check_all_services, check_service
import asyncio
from contextlib import asynccontextmanager, suppress
from monitor import monitor_services

@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(monitor_services())

    yield

    task.cancel()
    with suppress(asyncio.CancelledError):
        await task

app = FastAPI(lifespan=lifespan)

@app.get("/")
def home():
    return {"message": "Welcome to CloudOps"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/services")
def get_services():
    return services

@app.get("/services/{service_id}")
def get_service(service_id: int):
    for service in services:
        if service["id"] == service_id:
            return service

    raise HTTPException(
        status_code=404,
        detail="Service not found"
    )
    
@app.get("/metrics")
def get_metrics():
    return calculate_metrics()