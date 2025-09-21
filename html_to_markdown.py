#!/usr/bin/env python3

import re
from bs4 import BeautifulSoup
import sys
import os

# Import functions from our existing scripts
from extract_html_metadata import extract_metadata_from_soup
from extract_html_body import extract_body_from_soup

def title_to_filename(title):
    """Convert title to markdown filename format."""
    # Convert to lowercase
    filename = title.lower()

    # Replace common characters and symbols
    filename = re.sub(r'[^\w\s-]', '', filename)  # Remove non-alphanumeric except spaces and hyphens
    filename = re.sub(r'\s+', '-', filename)       # Replace spaces with hyphens
    filename = re.sub(r'-+', '-', filename)        # Replace multiple hyphens with single hyphen
    filename = filename.strip('-')                 # Remove leading/trailing hyphens

    # Add .md extension
    return f"{filename}.md"

def convert_html_to_markdown(html_file_path, output_dir="content/articles"):
    """Convert HTML file to markdown with proper front matter and save to file."""

    if not os.path.exists(html_file_path):
        print(f"Error: File {html_file_path} does not exist")
        return None

    with open(html_file_path, 'r', encoding='utf-8') as file:
        content = file.read()

    soup = BeautifulSoup(content, 'html.parser')

    # Extract metadata using existing function
    title, date, category, tags = extract_metadata_from_soup(soup)

    # Extract body content using existing function
    body_content = extract_body_from_soup(soup)
    if body_content is None:
        return None

    # Create front matter
    front_matter = f"""Title: {title}
Date: {date}
Category: {category}"""

    if tags:
        front_matter += f"\nTags: {tags}"

    front_matter += "\n\n"

    # Combine front matter and body
    full_content = front_matter + body_content

    # Generate filename
    filename = title_to_filename(title)

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Write to file
    output_path = os.path.join(output_dir, filename)
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(full_content)

    print(f"Successfully converted {html_file_path} to {output_path}")
    return output_path

def main():
    if len(sys.argv) < 2:
        print("Usage: python html_to_markdown.py <html_file_path> [output_dir]")
        sys.exit(1)

    html_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "content/articles"

    result = convert_html_to_markdown(html_file, output_dir)

    if not result:
        sys.exit(1)

if __name__ == "__main__":
    main()