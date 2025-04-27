class TimelineRenderer:
    """
    Responsible for rendering interactive ASCII timelines for code execution traces.
    """
    def __init__(self, timeline_data):
        self.timeline_data = timeline_data

    def render(self, highlight=None):
        output_lines = ["Timeline:"]
        for idx, event in enumerate(self.timeline_data):
            line = self._format_event(event, highlight and idx == highlight)
            output_lines.append(line)
        return '\n'.join(output_lines)

    def _format_event(self, event, is_highlighted):
        base = f"[{event['start']}-{event['end']}] {event['function']} | CPU: {event['cpu']}%"
        if is_highlighted:
            return f">>> {base} <<<"
        return base
