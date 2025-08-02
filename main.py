from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import markdown
import os
from pathlib import Path
from datetime import datetime
import re
import yaml

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Configuration
ARTICLES_DIR = "articles"
TEMPLATE_DIR = "templates"
STATIC_DIR = "static"

# Mount static files - this serves files from the static directory
# Create the static directory if it doesn't exist
Path(STATIC_DIR).mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

def parse_front_matter(content):
    """Parse YAML front matter from markdown content"""
    if content.startswith('---\n'):
        try:
            # Find the end of front matter
            end_idx = content.find('\n---\n', 4)
            if end_idx != -1:
                front_matter = content[4:end_idx]
                remaining_content = content[end_idx + 5:]
                metadata = yaml.safe_load(front_matter)
                return metadata, remaining_content
        except yaml.YAMLError:
            pass
    return {}, content

def extract_date_from_filename(filename):
    """Extract date from filename pattern like 2024-01-15-title.md"""
    # Pattern: YYYY-MM-DD-title
    date_pattern = r'^(\d{4})-(\d{1,2})-(\d{1,2})-'
    match = re.match(date_pattern, filename)
    if match:
        year, month, day = match.groups()
        try:
            return datetime(int(year), int(month), int(day))
        except ValueError:
            pass
    return None

def get_articles():
    """Read all markdown files and return article metadata"""
    articles = []
    articles_path = Path(ARTICLES_DIR)
    
    if not articles_path.exists():
        return articles
    
    for md_file in articles_path.glob("*.md"):
        # Read the file
        content = md_file.read_text(encoding='utf-8')
        
        # Parse front matter
        metadata, content_without_frontmatter = parse_front_matter(content)
        
        # Extract title
        title = metadata.get('title')
        if not title:
            # Try to get from first line if it starts with #
            lines = content_without_frontmatter.split('\n')
            if lines and lines[0].startswith('# '):
                title = lines[0][2:].strip()
            else:
                # Clean up filename as title
                title = md_file.stem.replace('-', ' ').replace('_', ' ')
                # Remove date prefix if present
                title = re.sub(r'^\d{4} \d{1,2} \d{1,2} ', '', title)
        
        # Extract date (priority: front matter > filename > file modification time)
        article_date = None
        
        # 1. Try front matter date
        if 'date' in metadata:
            try:
                if isinstance(metadata['date'], str):
                    # Try to parse various date formats
                    for fmt in ['%Y-%m-%d', '%d/%m/%Y', '%m/%d/%Y', '%Y-%m-%d %H:%M:%S']:
                        try:
                            article_date = datetime.strptime(metadata['date'], fmt)
                            break
                        except ValueError:
                            continue
                elif isinstance(metadata['date'], datetime):
                    article_date = metadata['date']
            except (ValueError, TypeError):
                pass
        
        # 2. Try filename pattern
        if not article_date:
            article_date = extract_date_from_filename(md_file.name)
        
        # 3. Fall back to file modification time
        if not article_date:
            article_date = datetime.fromtimestamp(md_file.stat().st_mtime)
        
        articles.append({
            'filename': md_file.stem,
            'title': title,
            'date': article_date.strftime('%Y-%m-%d'),
            'date_obj': article_date,
            'path': str(md_file),
            'description': metadata.get('description', '')
        })
    
    # Sort by date, newest first
    articles.sort(key=lambda x: x['date_obj'], reverse=True)
    return articles

def get_article_content(filename):
    """Get the HTML content of a specific article"""
    md_path = Path(ARTICLES_DIR) / f"{filename}.md"
    
    if not md_path.exists():
        return None
    
    content = md_path.read_text(encoding='utf-8')
    
    # Parse front matter
    metadata, content_without_frontmatter = parse_front_matter(content)
    
    # Let's try the simplest possible approach first
    # Just use basic markdown with ALL available extensions
    html_content = markdown.markdown(
        content_without_frontmatter,
        extensions=[
            'markdown.extensions.fenced_code',
            'markdown.extensions.tables',
            'markdown.extensions.nl2br',
            'markdown.extensions.sane_lists'
        ]
    )
    
    # Extract title
    title = metadata.get('title')
    if not title:
        lines = content_without_frontmatter.split('\n')
        if lines and lines[0].startswith('# '):
            title = lines[0][2:].strip()
        else:
            title = filename.replace('-', ' ').replace('_', ' ')
            # Remove date prefix if present
            title = re.sub(r'^\d{4} \d{1,2} \d{1,2} ', '', title)
    
    # Extract date
    article_date = None
    if 'date' in metadata:
        try:
            if isinstance(metadata['date'], str):
                for fmt in ['%Y-%m-%d', '%d/%m/%Y', '%m/%d/%Y', '%Y-%m-%d %H:%M:%S']:
                    try:
                        article_date = datetime.strptime(metadata['date'], fmt)
                        break
                    except ValueError:
                        continue
            elif isinstance(metadata['date'], datetime):
                article_date = metadata['date']
        except (ValueError, TypeError):
            pass
    
    if not article_date:
        article_date = extract_date_from_filename(f"{filename}.md")
    
    if not article_date:
        article_date = datetime.fromtimestamp(md_path.stat().st_mtime)
    
    return {
        'title': title,
        'content': html_content,
        'filename': filename,
        'date': article_date.strftime('%Y-%m-%d'),
        'description': metadata.get('description', '')
    }

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Homepage showing list of all articles"""
    articles = get_articles()
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "articles": articles
    })

@app.get("/article/{filename}", response_class=HTMLResponse)
async def article_detail(request: Request, filename: str):
    """Individual article page"""
    article = get_article_content(filename)
    
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    return templates.TemplateResponse("article.html", {
        "request": request,
        "article": article
    })

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
