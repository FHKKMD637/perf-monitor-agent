"""CLI entry point for the performance monitor agent."""
import argparse

def main():
    parser = argparse.ArgumentParser(description="Performance Monitor Agent")
    parser.add_argument("--version", action="version", version="2.0.0")
    parser.add_argument("--status", action="store_true", help="Show agent status")
    args = parser.parse_args()
    if args.status:
        print("Agent running. Check ~/.local/share/perf-monitor/logs/ for details.")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
