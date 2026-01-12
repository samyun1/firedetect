from typing import Dict, List
import uuid

class DroneMission:
    def __init__(self, anomaly_id: str, latitude: float, longitude: float):
        self.id = str(uuid.uuid4())
        self.anomaly_id = anomaly_id
        self.latitude = latitude
        self.longitude = longitude
        self.status = "DISPATCHED_VERIFICATION" # Stages: VERIFICATION, CONFIRMED, SUPPRESSION_DISPATCHED, COMPLETED

class DroneOrchestrator:
    def __init__(self):
        self.active_missions: Dict[str, DroneMission] = {}

    def dispatch_verification(self, anomaly: Dict) -> str:
        """
        Dispatches Drone A (sensing) to the location.
        """
        mission = DroneMission(
            anomaly_id=anomaly.get("id", "unknown"),
            latitude=anomaly["latitude"],
            longitude=anomaly["longitude"]
        )
        self.active_missions[mission.id] = mission
        print(f"Dispatching Verification Drone to {mission.latitude}, {mission.longitude}")
        return mission.id

    def confirm_fire(self, mission_id: str):
        """
        Called when Drone A confirms fire via smoke/IR.
        """
        if mission_id in self.active_missions:
            self.active_missions[mission_id].status = "CONFIRMED"
            print(f"Fire CONFIRMED at mission {mission_id}")

    def dispatch_suppression(self, mission_id: str):
        """
        Dispatches Drone B (suppression) to the location.
        """
        if mission_id in self.active_missions:
            self.active_missions[mission_id].status = "SUPPRESSION_DISPATCHED"
            print(f"Dispatching Suppression Drone to mission {mission_id}")
            # Notify fire agency
            self._notify_agency(self.active_missions[mission_id])

    def _notify_agency(self, mission: DroneMission):
        print(f"ALERT: Fire confirmed at {mission.latitude}, {mission.longitude}. Agency notified!")
