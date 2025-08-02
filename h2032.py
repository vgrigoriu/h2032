#!/usr/bin/env python3

import argparse
from database import init_database, get_albums


def list_albums(args):
    """List albums."""
    number_filter = getattr(args, 'number', None)
    albums = get_albums(number=number_filter)

    for number, title in albums:
        if title:
            print(f"{number} - {title}")
        else:
            print(f"{number}")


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

    args = parser.parse_args()

    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
