#!/usr/bin/env python3

import re
from bs4 import BeautifulSoup
from datetime import datetime
import sys
import os

def extract_metadata_from_html(html_file_path):
    """Extract Title, Date, and Category from an HTML file and format as markdown front matter."""

    if not os.path.exists(html_file_path):
        print(f"Error: File {html_file_path} does not exist")
        return None

    with open(html_file_path, 'r', encoding='utf-8') as file:
        content = file.read()

    soup = BeautifulSoup(content, 'html.parser')
    title, date, category, tags = extract_metadata_from_soup(soup)

    # Format as markdown front matter
    front_matter = f"""Title: {title}
Date: {date}
Category: {category}"""

    if tags:
        front_matter += f"\nTags: {tags}"

    return front_matter

def extract_metadata_from_soup(soup):
    """Extract Title, Date, and Category from HTML soup."""

    # Extract title - remove site name suffix
    title_tag = soup.find('title')
    if title_tag:
        title_text = title_tag.get_text()
        # Remove common site name suffixes
        title_text = re.sub(r'\s*[–—-]\s*Langston Software\s*$', '', title_text)
        # Decode HTML entities like &#8211; (en dash)
        title_text = title_text.replace('&#8211;', '–').replace('&amp;', '&').strip()
    else:
        title_text = "Unknown Title"

    # Extract date from entry-date published datetime attribute
    date_tag = soup.find('time', class_='entry-date published')
    if date_tag and date_tag.get('datetime'):
        datetime_str = date_tag.get('datetime')
        # Parse datetime string like "2016-02-10T20:59:03-05:00"
        try:
            dt = datetime.fromisoformat(datetime_str.replace('Z', '+00:00'))
            date_text = dt.strftime('%Y-%m-%d %H:%M')
        except ValueError:
            # Fallback to just the date part
            date_text = datetime_str.split('T')[0] + ' 00:00'
    else:
        date_text = "Unknown Date"

    # Extract categories from category links
    category_links = soup.find_all('a', rel='category tag')
    if category_links:
        categories = [link.get_text().strip() for link in category_links]
        category_text = categories[0]  # First category goes to Category field
        tags_text = ', '.join(categories[1:]) if len(categories) > 1 else None  # Rest go to Tags
    else:
        category_text = "Uncategorized"
        tags_text = None

    return title_text, date_text, category_text, tags_text

def main():
    if len(sys.argv) != 2:
        print("Usage: python extract_html_metadata.py <html_file_path>")
        sys.exit(1)

    html_file = sys.argv[1]
    metadata = extract_metadata_from_html(html_file)

    if metadata:
        print(metadata)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()