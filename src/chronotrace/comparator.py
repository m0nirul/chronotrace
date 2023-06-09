import os
from typing import List, Dict, Any
from .timeline import Timeline

class TimelineComparator:
    """
    Compares multiple Timeline instances and generates a comparative analysis report.
    """
    def __init__(self, timelines: List[Timeline], run_labels: List[str] = None):
        if run_labels and (len(run_labels) != len(timelines)):
            raise ValueError("run_labels length must match timelines length")
        self.timelines = timelines
        self.run_labels = run_labels if run_labels else [f"Run {i+1}" for i in range(len(timelines))]

    def compare_duration(self) -> Dict[str, float]:
        """Compare total duration of each timeline."""
        return {
            label: timeline.total_duration()
            for label, timeline in zip(self.run_labels, self.timelines)
        }

    def compare_function_calls(self) -> Dict[str, Dict[str, int]]:
        """Compare number of calls per function for each run."""
        return {
            label: timeline.function_call_counts()
            for label, timeline in zip(self.run_labels, self.timelines)
        }

    def generate_comparative_report(self) -> str:
        """Generate ASCII comparative report for all timelines."""
        duration_report = self.compare_duration()
        calls_report = self.compare_function_calls()

        report_lines = ["Comparative Timeline Analysis:\n"]

        report_lines.append("Total Duration (seconds):")
        for label in self.run_labels:
            report_lines.append(f"  - {label}: {duration_report[label]:.4f}")
        report_lines.append("")

        all_funcs = set()
        for calls in calls_report.values():
            all_funcs.update(calls.keys())

        report_lines.append("Function Call Counts:")
        for func in sorted(all_funcs):
            line = f"  {func}: "
            line += ", ".join(
                f"{label}={calls_report[label].get(func, 0)}"
                for label in self.run_labels
            )
            report_lines.append(line)

        return "\n".join(report_lines)
