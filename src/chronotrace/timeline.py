import time
from typing import List, Dict, Any

class TimelineEvent:
    def __init__(self, timestamp: float, event_type: str, details: Dict[str, Any]):
        self.timestamp = timestamp
        self.event_type = event_type
        self.details = details

    def __repr__(self):
        detail_str = ', '.join(f'{k}: {v}' for k, v in self.details.items())
        return f"[{self.timestamp:.6f}] {self.event_type}: {detail_str}"

class Timeline:
    def __init__(self):
        self.events: List[TimelineEvent] = []

    def record(self, event_type: str, **details):
        timestamp = time.time()
        self.events.append(TimelineEvent(timestamp, event_type, details))

    def get_events(self) -> List[TimelineEvent]:
        return self.events

    def __repr__(self):
        return '\n'.join(str(event) for event in self.events)
