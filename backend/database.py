#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 18:29:59 2026

@author: gsnavyatha
"""

import os
import psycopg

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "dbname=cloudops"
)


def get_connection():
    return psycopg.connect(DATABASE_URL)


def save_health_check(service):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO health_checks
                (service_id, service_name, status, latency_ms)
                VALUES (%s, %s, %s, %s)
            """, (
                service["id"],
                service["name"],
                service["status"],
                service["latency_ms"]
            ))

def update_incident(service):
    with get_connection() as conn:
        with conn.cursor() as cursor:

            cursor.execute("""
                SELECT id FROM incidents
                WHERE service_id = %s
                AND status = 'open'
            """, (service["id"],))

            incident = cursor.fetchone()

            if service["status"] == "unhealthy":
                if incident is None:
                    cursor.execute("""
                        INSERT INTO incidents
                        (service_id, service_name,
                         status, severity, description)
                        VALUES (%s, %s, %s, %s, %s)
                    """, (
                        service["id"],
                        service["name"],
                        "open",
                        "critical",
                        service["name"] + " is unavailable"
                    ))

            elif service["status"] == "healthy":
                if incident is not None:
                    cursor.execute("""
                        UPDATE incidents
                        SET status = 'resolved',
                            resolved_at = CURRENT_TIMESTAMP
                        WHERE id = %s
                    """, (incident[0],))
if __name__ == "__main__":
    with get_connection() as conn:
        print("PostgreSQL connection successful!")
def get_latency_history():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT
                    DATE_TRUNC('minute', checked_at) AS time,
                    ROUND(AVG(latency_ms)::numeric, 2)
                FROM health_checks
                WHERE checked_at >= NOW() - INTERVAL '30 minutes'
                    AND status = 'healthy'
                GROUP BY 1
                ORDER BY 1;
            """)

            rows = cursor.fetchall()

    history = []

    for row in rows:
        history.append({
            "time": row[0].isoformat(),
            "average_latency": float(row[1])
        })

    return history

def get_incidents():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT id, service_id, service_name,
                       status, severity, description,
                       started_at, resolved_at
                FROM incidents
                ORDER BY started_at DESC;
            """)

            rows = cursor.fetchall()

    incidents = []

    for row in rows:
        incidents.append({
            "id": row[0],
            "service_id": row[1],
            "service_name": row[2],
            "status": row[3],
            "severity": row[4],
            "description": row[5],
            "started_at": row[6].isoformat(),
            "resolved_at": row[7].isoformat() if row[7] else None
        })

    return incidents