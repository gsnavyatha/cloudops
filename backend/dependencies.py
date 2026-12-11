#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 18:57:10 2026

@author: gsnavyatha
"""

dependencies = {
    1: [],
    2: [],
    3: [1, 2],
    4: [],
    5: [3, 4],
    6: [3],
    7: [2],
    8: [3, 1],
    9: [4],
    10: [7, 9, 5]
}


def find_failed_dependencies(service_id, service_map, visited, root_id=None):
    if root_id is None:
        root_id = service_id

    if service_id in visited:
        return set()

    visited.add(service_id)
    failed = set()

    for dependency_id in dependencies.get(service_id, []):
        dependency = service_map.get(dependency_id)

        if dependency is None:
            continue

        if dependency_id != root_id and dependency["status"] == "unhealthy":
            failed.add(dependency["name"])

        failed.update(
            find_failed_dependencies(
                dependency_id, service_map, visited, root_id
            )
        )

    return failed


def analyze_dependencies(services):
    service_map = {
        service["id"]: service
        for service in services
    }

    results = []

    for service in services:
        failed = find_failed_dependencies(
            service["id"], service_map, set()
        )

        results.append({
            "service_id": service["id"],
            "service_name": service["name"],
            "status": service["status"],
            "dependency_status": (
                "affected" if failed else "normal"
            ),
            "failed_dependencies": sorted(failed),
            "dependencies": dependencies.get(service["id"], [])
        })

    return results