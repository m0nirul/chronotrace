import argparse
from .timeline import Timeline


def main():
    parser = argparse.ArgumentParser(description="Chronotrace - interactive timeline visualizer")
    parser.add_argument('--demo', action='store_true', help='Render a demo timeline')
    args = parser.parse_args()

    if args.demo:
        timeline = Timeline()
        # Simulated demo events
        timeline.add_event('load_data', 0.0, 0.1)
        timeline.add_event('preprocess', 0.12, 0.6)
        timeline.add_event('train', 0.61, 2.3)
        timeline.add_event('evaluate', 2.32, 2.86)
        print(timeline.render_ascii())
    else:
        print("Use --demo to see an example timeline.")

if __name__ == "__main__":
    main()
