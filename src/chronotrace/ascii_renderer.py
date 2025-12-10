class ASCIITimelineRenderer:
    """
    Renders timeline data as interactive ASCII art for terminal display.
    """
    def render(self, timeline_data):
        """
        Render the timeline as ASCII art.

        Args:
            timeline_data (list): List of dicts containing timeline events.
        Returns:
            str: ASCII Art representation of the timeline.
        """
        if not timeline_data:
            return "No timeline data."

        output = []
        max_time = max(event['end'] for event in timeline_data)
        min_time = min(event['start'] for event in timeline_data)
        total_length = 80
        time_scale = (max_time - min_time) / total_length if max_time > min_time else 1

        for event in timeline_data:
            rel_start = int((event['start'] - min_time) / time_scale)
            rel_end = int((event['end'] - min_time) / time_scale)
            bar = ' ' * rel_start + '=' * max(1, rel_end - rel_start)
            line = f"{event['name']:20s}|{bar: <{total_length}}| {event['end']-event['start']:.4f}s"
            output.append(line)
        return "\n".join(output)
