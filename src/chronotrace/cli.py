import sys
import argparse
from .timeline import Timeline
from .profiler import Profiler
from .comparator import TimelineComparator

def main():
    parser = argparse.ArgumentParser(description="ChronoTrace CLI Tool")
    subparsers = parser.add_subparsers(dest="command")

    # Timeline visualization
    timeline_parser = subparsers.add_parser("timeline", help="Visualize a profiling run timeline")
    timeline_parser.add_argument("profile", help="Path to profiler data file")

    # Comparative analysis
    compare_parser = subparsers.add_parser("compare", help="Compare multiple profiling runs")
    compare_parser.add_argument("profiles", nargs='+', help="List of profiler data files to compare")
    compare_parser.add_argument("--labels", nargs='+', help="Optional labels for each run")

    args = parser.parse_args()

    if args.command == "timeline":
        timeline = Timeline.load(args.profile)
        print(timeline.render_ascii())
    elif args.command == "compare":
        timelines = [Timeline.load(p) for p in args.profiles]
        comparator = TimelineComparator(timelines, args.labels)
        print(comparator.generate_comparative_report())
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
