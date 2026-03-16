#!/usr/bin/env python3
"""
Main entry point for the Library Management System.
"""

from src.cli import LibraryCLI


def main():
    """Run the Library Management System."""
    cli = LibraryCLI()
    cli.run()


if __name__ == "__main__":
    main()
