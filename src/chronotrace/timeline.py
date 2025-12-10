from .ascii_renderer import ASCIITimelineRenderer

class Timeline:
    def __init__(self):
        self.events = []
        self.renderer = ASCIITimelineRenderer()

    def add_event(self, name, start, end):
        self.events.append({
            'name': name,
            'start': start,
            'end': end
        })

    def render_ascii(self):
        return self.renderer.render(self.events)
