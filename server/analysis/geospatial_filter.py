import geopandas as gpd
from shapely.geometry import Point
from typing import List
from ingestion.nasa_firms import ThermalAnomaly

class GeospatialFilter:
    def __init__(self, urban_areas_geojson: Optional[str] = None):
        """
        urban_areas_geojson: Path to a GeoJSON file containing urban area polygons.
        If None, a mock filter is used.
        """
        if urban_areas_geojson:
            self.urban_gdf = gpd.read_file(urban_areas_geojson)
        else:
            self.urban_gdf = None

    def filter_urban_anomalies(self, anomalies: List[ThermalAnomaly]) -> List[ThermalAnomaly]:
        """
        Filters out anomalies that fall within urban areas.
        """
        if self.urban_gdf is None:
            # Mock logic: discard if in a specific "urban-like" lat/lon range for demo
            # Or just return all for now until dataset is loaded.
            return [a for a in anomalies if not self._is_mock_urban(a.latitude, a.longitude)]
        
        # Real logic using GeoPandas
        points = [Point(a.longitude, a.latitude) for a in anomalies]
        anomalies_gdf = gpd.GeoDataFrame(anomalies, geometry=points, crs="EPSG:4326")
        
        # Spatial join to find intersection with urban polygons
        # We keep points that DO NOT intersect
        filtered_gdf = gpd.sjoin(anomalies_gdf, self.urban_gdf, how="left", predicate="intersects")
        non_urban = filtered_gdf[filtered_gdf["index_right"].isna()]
        
        return [ThermalAnomaly(**row.drop(columns=["geometry", "index_right"]).to_dict()) for _, row in non_urban.iterrows()]

    def _is_mock_urban(self, lat: float, lon: float) -> bool:
        """
        Simple mock: Discard anomalies very close to (0,0) or specific major cities
        for demonstration purposes.
        """
        # Example: Mocking Manhattan area roughly
        if 40.70 <= lat <= 40.85 and -74.02 <= lon <= -73.90:
            return True
        return False
