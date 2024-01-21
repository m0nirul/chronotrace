import datetime
from collections import defaultdict

def generate_ascii_timeline(events):
    """
    Generates an ASCII timeline of code execution events, taking into account overlapping events.
    events: List of dicts: {name, start, end}
    """
    # Find span of timeline
    if not events:
        return "No events to display."
    min_time = min(e['start'] for e in events)
    max_time = max(e['end'] for e in events)
    duration = (max_time - min_time).total_seconds()
    if duration == 0:
        duration = 1  # Prevent division by zero

    # Assign rows for overlapping events
    layered_events = []  # List of lists, each row is list of events
    for event in sorted(events, key=lambda e: e['start']):
        placed = False
        for row in layered_events:
            if all(e['end'] <= event['start'] or e['start'] >= event['end'] for e in row):
                row.append(event)
                placed = True
                break
        if not placed:
            layered_events.append([event])

    term_width = 80
    timeline_str = ""
    time_scale = term_width / duration
    for row in layered_events:
        row_str = [' '] * term_width
        for event in row:
            start_pos = int((event['start'] - min_time).total_seconds() * time_scale)
            end_pos = int((event['end'] - min_time).total_seconds() * time_scale)
            end_pos = max(start_pos + 1, end_pos) # ensure visible bar
            label = event['name']
            bar_length = end_pos - start_pos
            bar = label[:bar_length].ljust(bar_length, '=')
            for i in range(start_pos, min(end_pos, term_width)):
                row_str[i] = bar[i - start_pos]
        timeline_str += ''.join(row_str) + '\n'
    # Add legend
    timeline_str += f"Start: {min_time}    End: {max_time}\n"
    return timeline_str

# Example usage and tests omitted for brevity
