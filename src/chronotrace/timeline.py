from typing import List, Dict, Any

def generate_ascii_timeline(events: List[Dict[str, Any]], width: int = 80) -> str:
    """
    Generates an interactive ASCII timeline from a list of events.
    
    Args:
        events (List[Dict[str, Any]]): A list of event dictionaries. Each event should contain at least 'start', 'end', and 'label' keys.
        width (int, optional): Width of the timeline in characters. Defaults to 80.
    
    Returns:
        str: ASCII timeline string.
    """
    # Calculate the min/max time
    min_time = min(event['start'] for event in events)
    max_time = max(event['end'] for event in events)
    duration = max_time - min_time or 1
    timeline = []
    for event in events:
        start_pos = int((event['start'] - min_time) / duration * (width - 1))
        end_pos = int((event['end'] - min_time) / duration * (width - 1))
        line = [' '] * width
        for i in range(start_pos, end_pos + 1):
            line[i] = '='
        label = event.get('label', '')
        line = ''.join(line)
        timeline.append(f"{line} {label}")
    return '\n'.join(timeline)

def timeline_summary(events: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Aggregates timeline events and provides a summary of execution.

    Args:
        events (List[Dict[str, Any]]): List of event dictionaries.

    Returns:
        Dict[str, Any]: Summary including duration and event count.
    """
    if not events:
        return {"duration": 0, "count": 0}
    min_start = min(event['start'] for event in events)
    max_end = max(event['end'] for event in events)
    count = len(events)
    return {
        "duration": max_end - min_start,
        "count": count
    }
