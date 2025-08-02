#!/usr/bin/env python3

import argparse
from database import init_database, get_albums, get_symphonies


def list_albums(args):
    """List albums."""
    number_filter = getattr(args, 'number', None)
    albums = get_albums(number=number_filter)

    for number, title in albums:
        if title:
            print(f"{number} - {title}")
        else:
            print(f"{number}")


def format_symphony(number, key=None, nickname=None):
    """Format a symphony in classical style."""
    output = f"Symphony No. {number}"
    if key:
        output += f" in {key}"
    if nickname:
        output += f', "{nickname}"'
    return output


def list_symphonies(args):
    """List symphonies."""
    number_filter = getattr(args, 'number', None)
    symphonies = get_symphonies(number=number_filter)

    for number, _, key, nickname in symphonies:
        print(format_symphony(number, key, nickname))


def main():
    init_database()

    parser = argparse.ArgumentParser(description='Haydn Symphony Database CLI')
    subparsers = parser.add_subparsers(dest='noun', help='Available commands')

    # Albums subcommand
    albums_parser = subparsers.add_parser('albums', aliases=['a'], help='Album operations')
    albums_parser.add_argument('--number', '-n', type=int, help='List only the album with the given number')
    albums_parser.set_defaults(func=list_albums)  # Default to list when no verb specified
    albums_subparsers = albums_parser.add_subparsers(dest='verb', help='Album actions')

    # Albums list subcommand
    albums_list_parser = albums_subparsers.add_parser('list', aliases=['l'], help='List albums')
    albums_list_parser.add_argument('--number', '-n', type=int, help='List only the album with the given number')
    albums_list_parser.set_defaults(func=list_albums)

    # Symphonies subcommand
    symphonies_parser = subparsers.add_parser('symphonies', aliases=['s'], help='Symphony operations')
    symphonies_parser.add_argument('--number', '-n', type=int, help='List only the symphony with the given number')
    symphonies_parser.set_defaults(func=list_symphonies)  # Default to list when no verb specified
    symphonies_subparsers = symphonies_parser.add_subparsers(dest='verb', help='Symphony actions')

    # Symphonies list subcommand
    symphonies_list_parser = symphonies_subparsers.add_parser('list', aliases=['l'], help='List symphonies')
    symphonies_list_parser.add_argument('--number', '-n', type=int, help='List only the symphony with the given number')
    symphonies_list_parser.set_defaults(func=list_symphonies)

    args = parser.parse_args()

    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
