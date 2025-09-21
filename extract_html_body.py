#!/usr/bin/env python3

import re
from bs4 import BeautifulSoup, NavigableString
import sys
import os

def html_to_markdown(element):
    """Convert HTML elements to markdown-friendly syntax."""
    if isinstance(element, NavigableString):
        # Clean up text content but preserve internal spacing
        text = str(element)
        # Decode common HTML entities
        text = text.replace('&quot;', '"').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
        return text

    tag_name = element.name.lower()
    content = ''.join(html_to_markdown(child) for child in element.children)

    if tag_name == 'h1':
        return f"\n# {content.strip()}\n\n"
    elif tag_name == 'h2':
        return f"\n## {content.strip()}\n\n"
    elif tag_name == 'h3':
        return f"\n### {content.strip()}\n\n"
    elif tag_name == 'h4':
        return f"\n#### {content.strip()}\n\n"
    elif tag_name == 'h5':
        return f"\n##### {content.strip()}\n\n"
    elif tag_name == 'h6':
        return f"\n###### {content.strip()}\n\n"
    elif tag_name == 'p':
        return f"{content.strip()}\n\n"
    elif tag_name == 'pre':
        # Handle code blocks
        return f"```\n{content.strip()}\n```\n\n"
    elif tag_name == 'code':
        # Inline code
        return f"`{content.strip()}`"
    elif tag_name == 'strong' or tag_name == 'b':
        # Add spaces around bold text if needed
        formatted = f"**{content.strip()}**"
        # Check if we need spaces before/after by looking at siblings
        needs_space_before = _needs_space_before(element)
        needs_space_after = _needs_space_after(element)
        if needs_space_before:
            formatted = " " + formatted
        if needs_space_after:
            formatted = formatted + " "
        return formatted
    elif tag_name == 'em' or tag_name == 'i':
        # Add spaces around italic text if needed
        formatted = f"*{content.strip()}*"
        # Check if we need spaces before/after by looking at siblings
        needs_space_before = _needs_space_before(element)
        needs_space_after = _needs_space_after(element)
        if needs_space_before:
            formatted = " " + formatted
        if needs_space_after:
            formatted = formatted + " "
        return formatted
    elif tag_name == 'a':
        href = element.get('href', '')
        if href:
            return f"[{content.strip()}]({href})"
        else:
            return content
    elif tag_name == 'ul':
        return f"{content}\n"
    elif tag_name == 'ol':
        return f"{content}\n"
    elif tag_name == 'li':
        return f"- {content.strip()}\n"
    elif tag_name == 'blockquote':
        # Add > prefix to each line
        lines = content.strip().split('\n')
        quoted_lines = [f"> {line}" for line in lines if line.strip()]
        return '\n'.join(quoted_lines) + '\n\n'
    elif tag_name == 'br':
        return '\n'
    elif tag_name in ['div', 'span', 'article', 'section']:
        # Just return content for structural elements
        return content
    else:
        # For unknown tags, just return the content
        return content

def _needs_space_before(element):
    """Check if element needs a space before it."""
    prev_sibling = element.previous_sibling
    if prev_sibling is None:
        return False
    if isinstance(prev_sibling, NavigableString):
        text = str(prev_sibling)
        return text and not text.endswith(' ')
    return True

def _needs_space_after(element):
    """Check if element needs a space after it."""
    next_sibling = element.next_sibling
    if next_sibling is None:
        return False
    if isinstance(next_sibling, NavigableString):
        text = str(next_sibling)
        return text and not text.startswith(' ')
    return True

def extract_body_from_html(html_file_path):
    """Extract article body content from HTML file and convert to markdown."""

    if not os.path.exists(html_file_path):
        print(f"Error: File {html_file_path} does not exist")
        return None

    with open(html_file_path, 'r', encoding='utf-8') as file:
        content = file.read()

    soup = BeautifulSoup(content, 'html.parser')
    return extract_body_from_soup(soup)

def extract_body_from_soup(soup):
    """Extract article body content from HTML soup and convert to markdown."""

    # Find the article tag
    article = soup.find('article')
    if not article:
        print("Error: No <article> tag found in HTML")
        return None

    # Find the entry-content div within the article
    entry_content = article.find('div', class_='entry-content')
    if not entry_content:
        print("Error: No entry-content div found in article")
        return None

    # Convert to markdown
    markdown_content = html_to_markdown(entry_content)

    # Clean up extra whitespace
    markdown_content = re.sub(r'\n\s*\n\s*\n', '\n\n', markdown_content)
    markdown_content = markdown_content.strip()

    return markdown_content

def main():
    if len(sys.argv) != 2:
        print("Usage: python extract_html_body.py <html_file_path>")
        sys.exit(1)

    html_file = sys.argv[1]
    body_content = extract_body_from_html(html_file)

    if body_content:
        print(body_content)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()