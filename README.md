# bookbot

BookBot is my first [Boot.dev](https://www.boot.dev) project!

## Usage

```bash
python3 main.py <path_to_book>
```

Example:

```bash
python3 main.py books/frankenstein.txt
```

## Books

The `books/` directory is **not** included in this repository to avoid
committing unnecessary content. BookBot works with any plain text (`.txt`)
file, so you can analyze any book of your choice.

To reproduce the default examples used during development, download the
following public-domain texts from [Project Gutenberg](https://www.gutenberg.org)
into a local `books/` folder at the root of the project:

| File | Source |
| --- | --- |
| `books/frankenstein.txt` | <https://www.gutenberg.org/cache/epub/84/pg84.txt> |
| `books/mobydick.txt` | <https://www.gutenberg.org/cache/epub/2701/pg2701.txt> |
| `books/prideandprejudice.txt` | <https://www.gutenberg.org/cache/epub/1342/pg1342.txt> |

Quick setup from the project root:

```bash
mkdir -p books
curl -L -o books/frankenstein.txt       https://www.gutenberg.org/cache/epub/84/pg84.txt
curl -L -o books/mobydick.txt           https://www.gutenberg.org/cache/epub/2701/pg2701.txt
curl -L -o books/prideandprejudice.txt  https://www.gutenberg.org/cache/epub/1342/pg1342.txt
```
