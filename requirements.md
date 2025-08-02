# Haydn Symphony Database CLI Requirements

## Overview
A command-line interface (CLI) application to manage a SQLite database of Haydn symphonies and their albums.

## Database Schema

### Tables
1. **albums**
   - `number` (INTEGER, PRIMARY KEY) - Album ID
   - `title` (TEXT, OPTIONAL) - Album title

2. **symphonies**
   - `number` (INTEGER, PRIMARY KEY) - Symphony ID
   - `album` (INTEGER, FOREIGN KEY, OPTIONAL) - References albums.number
   - `key` (TEXT, OPTIONAL) - Musical key
   - `nickname` (TEXT, OPTIONAL) - Symphony nickname

## CLI Structure

### Command Format
```
$noun $verb --options
```

### Nouns
- `albums` (short: `a`)
- `symphonies` (short: `s`)

### Verbs
- `list` (short: `l`) - **Default verb, can be omitted**
- `add` (short: `a`)
- `edit` (short: `e`)

### Examples
- `albums list` or `a l` or `a` (list is default)
- `symphonies add` or `s a`
- `albums edit` or `a e`

## Command Options

### Albums List (`albums list` / `a l` / `a`)
All options are optional:
- `--symphony` / `-s` <number> - List only the album containing the given symphony
- `--number` / `-n` <number> - List only the album with the given number
- `--title` / `-t` <string> - List only albums whose titles match the argument
- `--include-symphonies` / `-i` - Also list symphonies on each album, otherwise only print number and title

**Examples:**
- `a -s 34` - List album containing symphony 34
- `albums --title "tempest"` - List albums with "tempest" in title
- `a -i` - List all albums with their symphonies

### Albums Add (`albums add` / `a a`)
- `--number` / `-n` <number> - **Required** - Album number
- `--title` / `-t` <string> - Optional - Album title
- `--symphonies` / `-s` <numbers> - Optional - Comma-separated list of symphony numbers

**Example:**
- `a a -n 12 -t "The Tempest" -s "94,96,104"`

### Albums Edit (`albums edit` / `a e`)
- `--number` / `-n` <number> - **Required** - Album number to edit
- `--title` / `-t` <string> - **Required** - New album title

**Example:**
- `a e -n 12 -t "The Tempest"`

### Symphonies List (`symphonies list` / `s l` / `s`)
All options are optional:
- `--album` / `-a` <number> - Only list symphonies on that album
- `--nickname` / `-t` <string> - List symphonies matching the argument
- `--key` / `-k` <string> - List symphonies in the given key
- `--number` / `-n` <number|range> - List symphony of that number or range (e.g., "16-20")
- `--no-album` - List symphonies with no album assigned

**Examples:**
- `s -a 12` - List symphonies on album 12
- `s -n 16-20` - List symphonies 16 through 20
- `s --no-album` - List symphonies not assigned to any album

### Symphonies Add (`symphonies add` / `s a`)
- `--number` / `-n` <number> - **Required** - Symphony number
- `--album` / `-a` <number> - Optional - Album number to assign to
- `--nickname` / `-t` <string> - Optional - Symphony nickname
- `--key` / `-k` <string> - Optional - Musical key

**Example:**
- `s a -n 94 -a 12 -t "Surprise" -k "G major"`

### Symphonies Edit (`symphonies edit` / `s e`)
- `--number` / `-n` <number> - **Required** - Symphony number to edit
- `--album` / `-a` <number> - Optional - New album assignment
- `--nickname` / `-t` <string> - Optional - New nickname
- `--key` / `-k` <string> - Optional - New key

**Example:**
- `s e -n 94 -t "The Surprise Symphony" -k "G major"`

## Implementation Notes

1. **Default behavior**: When no verb is specified, `list` is assumed
2. **Range support**: The `--number` option for symphonies list should support ranges (e.g., "16-20")
3. **Comma-separated lists**: The `--symphonies` option for albums add accepts comma-separated values
4. **Optional relationships**: Symphonies can exist without being assigned to an album
5. **Auto-creation of references**:
   - If an album references a symphony number that doesn't exist, create the symphony automatically
   - If a symphony references an album number that doesn't exist, create the album automatically
6. **Database**: Use SQLite for data persistence
7. **Error handling**: Provide clear error messages for invalid commands, missing required options, and database constraints
