"""Count the visible words in HTML files the way the bench does.

Usage: py .claude/scripts/word_count.py <file.html> [<file.html> ...]

Visible words are the text outside <script>, <style>, <template> and <title>, split on whitespace,
counting only tokens that hold a letter or digit; attribute values (such as data-why) are not
counted. Prints each file's words and minutes at 150 words a minute, then the total.
"""

import sys
from html.parser import HTMLParser

SKIP_TAGS = {"script", "style", "template", "title"}
WORDS_PER_MINUTE = 150


class Visible(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = []
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip.append(tag)
        self.parts.append(" ")

    def handle_endtag(self, tag):
        if self.skip and tag == self.skip[-1]:
            self.skip.pop()
        self.parts.append(" ")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def count(path):
    with open(path, encoding="utf-8") as f:
        parser = Visible()
        parser.feed(f.read())
        parser.close()
    return sum(1 for t in "".join(parser.parts).split() if any(ch.isalnum() for ch in t))


def main(paths):
    if not paths:
        print(__doc__.strip())
        return 2
    total = 0
    for path in paths:
        try:
            words = count(path)
        except OSError as e:
            print(f"{path}: cannot read ({e.strerror})")
            continue
        total += words
        print(f"{path}: {words} words, {words / WORDS_PER_MINUTE:.1f} min")
    if len(paths) > 1:
        print(f"total: {total} words, {total / WORDS_PER_MINUTE:.1f} min")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
