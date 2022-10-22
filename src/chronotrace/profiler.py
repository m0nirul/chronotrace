import sys
import threading
from typing import Callable, Any, List, Dict
from .timeline import Timeline

class Profiler:
    def __init__(self):
        self.timeline = Timeline()
        self.call_stack: List[str] = []
        self.resources: List[Dict[str, Any]] = []
        self.enabled = False

    def _trace_calls(self, frame, event, arg):
        if event == 'call':
            self.call_stack.append(frame.f_code.co_name)
            self.timeline.record('call', function=frame.f_code.co_name)
        elif event == 'return':
            func = self.call_stack.pop() if self.call_stack else None
            self.timeline.record('return', function=func)
        return self._trace_calls

    def start(self):
        self.enabled = True
        sys.settrace(self._trace_calls)

    def stop(self):
        sys.settrace(None)
        self.enabled = False

    def get_timeline(self) -> Timeline:
        return self.timeline
