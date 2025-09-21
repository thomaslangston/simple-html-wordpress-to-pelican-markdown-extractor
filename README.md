# Simple HTML WordPress to Pelican Markdown Extractor

A collection of Python scripts to extract content from WordPress HTML files and convert them to Pelican-compatible Markdown format.

## Features

- Extract metadata (title, date, category, tags) from WordPress HTML
- Extract article body content and convert to Markdown
- Convert HTML files to complete Markdown articles with front matter
- Generate SEO-friendly filenames from article titles

## Scripts

### `extract_html_metadata.py`
Extracts metadata from WordPress HTML files and formats as Pelican front matter.

```bash
python extract_html_metadata.py <html_file_path>
```

### `extract_html_body.py`
Extracts the article body content from HTML and converts to Markdown.

```bash
python extract_html_body.py <html_file_path>
```

### `html_to_markdown.py`
Complete conversion tool that combines metadata and body extraction to create full Markdown articles.

```bash
python html_to_markdown.py <html_file_path> [output_dir]
```

## Installation

### Using uv (recommended)

```bash
# Clone the repository
git clone <repository-url>
cd simple-html-wordpress-to-pelican-markdown-extractor

# Install dependencies
uv sync
```

### Using pip

```bash
pip install beautifulsoup4
```

## Usage

### Basic Conversion
```bash
python html_to_markdown.py my-wordpress-post.html
```

This will create a Markdown file in the `content/articles/` directory with:
- Pelican-compatible front matter (Title, Date, Category, Tags)
- Converted Markdown content
- SEO-friendly filename

### Custom Output Directory
```bash
python html_to_markdown.py my-wordpress-post.html custom/output/path
```

## HTML Structure Requirements

The scripts expect WordPress HTML with the following structure:
- `<article>` tag containing the post
- `<div class="entry-content">` for the main content
- `<time class="entry-date published">` for the publication date
- `<a rel="category tag">` for categories and tags

## License

MIT License - see [LICENSE](LICENSE) file for details.