from .renderer import TimelineRenderer

class Timeline:
    def __init__(self, events):
        self.events = events

    def get_timeline_data(self):
        """
        Prepares data for visualization; returns list of event dicts.
        """
        return [
            {
                'start': event['start'],
                'end': event['end'],
                'function': event['function'],
                'cpu': event['cpu']
            }
            for event in self.events
        ]

    def render(self, highlight=None):
        renderer = TimelineRenderer(self.get_timeline_data())
        return renderer.render(highlight=highlight)
