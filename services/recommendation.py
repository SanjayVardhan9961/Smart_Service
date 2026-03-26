"""
AI Recommendation Engine
==========================
Simple content-based recommendation:
  - Sorts services by rating (highest first)
  - Returns top 3 as "recommended"

This is imported by services/views.py and called on every page load.
"""


def recommend(services):
    """
    Given a list of Service objects, return the top 3 by rating.
    
    Args:
        services: list of Service model instances
    Returns:
        list of up to 3 Service instances (highest rated first)
    """
    # Sort descending by rating, return top 3
    sorted_services = sorted(services, key=lambda s: s.rating, reverse=True)
    return sorted_services[:3]
