"""
Geometric shape analysis for district fairness metrics.
"""

import numpy as np
from scipy.spatial import ConvexHull
import math
from shapely.geometry import Polygon
from shapely import minimum_bounding_circle


class GeometryService:
    """Service for computing geometric fairness metrics."""

    @staticmethod
    def _get_polygon(district_polygon):
        if isinstance(district_polygon, Polygon):
            return district_polygon
        return Polygon(district_polygon)
    
    @staticmethod
    def reock_score(district_polygon):
        """
        Compute the Reock score for a district.
        
        Reock Score = Area of district / Area of smallest enclosing circle
        Range: 0-1, higher is better (more compact)
        """
        poly = GeometryService._get_polygon(district_polygon)
        if poly.area == 0:
            return 0.0
        mbc = minimum_bounding_circle(poly)
        if mbc.area == 0:
            return 0.0
        score = poly.area / mbc.area
        return min(max(float(score), 0.0), 1.0)
    
    @staticmethod
    def convex_hull_ratio(district_polygon):
        """
        Compute the convex hull ratio for a district.
        
        Convex Hull Ratio = Area of district / Area of convex hull
        Range: 0-1, higher is better (less concave)
        """
        poly = GeometryService._get_polygon(district_polygon)
        if poly.area == 0:
            return 0.0
        hull = poly.convex_hull
        if hull.area == 0:
            return 0.0
        score = poly.area / hull.area
        return min(max(float(score), 0.0), 1.0)
    
    @staticmethod
    def polsby_popper_score(district_polygon):
        """
        Compute the Polsby-Popper score for a district.
        
        Polsby-Popper = 4π × Area / Perimeter²
        Range: 0-1, higher is better (more circular)
        """
        poly = GeometryService._get_polygon(district_polygon)
        if poly.length == 0:
            return 0.0
        score = (4 * math.pi * poly.area) / (poly.length ** 2)
        return min(max(float(score), 0.0), 1.0)
    
    @staticmethod
    def schwartzberg_score(district_polygon):
        """
        Compute the Schwartzberg score for a district.
        
        Schwartzberg = Perimeter / (2√(π × Area))
        Range: 1+, lower is better (more compact)
        """
        poly = GeometryService._get_polygon(district_polygon)
        if poly.area == 0:
            return 0.0
        score = poly.length / (2 * math.sqrt(math.pi * poly.area))
        return float(score)
    
    @staticmethod
    def compute_all_metrics(district_polygon):
        """
        Compute all geometric metrics for a district.
        
        Returns:
            dict: All fairness metrics
        """
        return {
            'reock_score': GeometryService.reock_score(district_polygon),
            'convex_hull_ratio': GeometryService.convex_hull_ratio(district_polygon),
            'polsby_popper': GeometryService.polsby_popper_score(district_polygon),
            'schwartzberg': GeometryService.schwartzberg_score(district_polygon),
        }
