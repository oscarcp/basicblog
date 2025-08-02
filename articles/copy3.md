---
title: Complete Markdown Guide and Examples
date: 2024-08-02
description: A comprehensive example showcasing all markdown features supported by this blog
---

# Complete Markdown Guide and Examples

This article demonstrates all the markdown features supported by our blog system. Use this as a reference for creating rich, well-formatted posts.

## Text Formatting

You can make text **bold**, *italic*, or ***bold and italic***. You can also use ~~strikethrough~~ text and `inline code` snippets.

### Emphasis Examples
- **Bold text** using double asterisks
- *Italic text* using single asterisks  
- ***Bold and italic*** using triple asterisks
- ~~Strikethrough~~ using double tildes
- `Inline code` using backticks

## Headers

# This is an H1 header
## This is an H2 header  
### This is an H3 header
#### This is an H4 header
##### This is an H5 header
###### This is an H6 header

## Lists

### Unordered Lists
- First item
- Second item
  - Nested item
  - Another nested item
- Third item

### Ordered Lists
1. First numbered item
2. Second numbered item
   1. Nested numbered item
   2. Another nested item
3. Third numbered item

### Task Lists
- [x] Completed task
- [ ] Incomplete task
- [ ] Another incomplete task

## Links and References

Here are some example links:
- [External link to Google](https://www.google.com)
- [Link to another article](/article/my-first-post)
- [Link with title](https://github.com "GitHub Homepage")

## Images

### Using Markdown Syntax
![Test Image](/static/test.png)

### Using HTML for More Control
<img src="/static/test.png" alt="Test Image with Custom Size" width="300" style="border: 2px solid #ddd; border-radius: 8px;">

### Image with Caption
![Test Image](/static/test.png)
*Figure 1: This is a test image demonstrating image embedding*

## Code Examples

### Inline Code
Use the `print()` function to output text in Python, or use `console.log()` in JavaScript.

### Code Blocks

#### Python Example
```python
def fibonacci(n):
    """Generate Fibonacci sequence up to n terms."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[i-1] + sequence[i-2])
    
    return sequence

# Generate first 10 Fibonacci numbers
result = fibonacci(10)
print(f"First 10 Fibonacci numbers: {result}")
```

#### JavaScript Example
```javascript
// Modern JavaScript with async/await
async function fetchUserData(userId) {
    try {
        const response = await fetch(`/api/users/${userId}`);
        const userData = await response.json();
        
        return {
            id: userData.id,
            name: userData.name,
            email: userData.email
        };
    } catch (error) {
        console.error('Error fetching user data:', error);
        throw error;
    }
}

// Usage
fetchUserData(123)
    .then(user => console.log(user))
    .catch(err => console.error(err));
```

#### HTML/CSS Example
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Example Page</title>
    <style>
        .highlight {
            background-color: #f0f8ff;
            padding: 10px;
            border-radius: 5px;
        }
    </style>
</head>
<body>
    <div class="highlight">
        <h1>Hello, World!</h1>
        <p>This is a sample HTML page.</p>
    </div>
</body>
</html>
```

#### SQL Example
```sql
-- Example database query
SELECT 
    u.id,
    u.username,
    u.email,
    COUNT(p.id) as post_count
FROM users u
LEFT JOIN posts p ON u.id = p.author_id
WHERE u.active = true
GROUP BY u.id, u.username, u.email
ORDER BY post_count DESC
LIMIT 10;
```

## Tables

| Feature | Supported | Notes |
|---------|-----------|-------|
| Headers | ✅ | H1-H6 supported |
| **Bold Text** | ✅ | Double asterisks |
| *Italic Text* | ✅ | Single asterisks |
| `Code` | ✅ | Inline and blocks |
| Links | ✅ | Internal and external |
| Images | ✅ | Markdown and HTML |
| Tables | ✅ | As shown here |

### Complex Table
| Language | Paradigm | Year | Popular Frameworks |
|----------|----------|------|-------------------|
| Python | Multi-paradigm | 1991 | Django, Flask, FastAPI |
| JavaScript | Multi-paradigm | 1995 | React, Vue, Angular |
| Rust | Systems | 2010 | Actix, Rocket, Warp |
| Go | Procedural | 2009 | Gin, Echo, Fiber |

## Blockquotes

> This is a simple blockquote.

> This is a longer blockquote that spans multiple lines.
> It can contain **formatted text** and `code snippets`.
> 
> You can also have multiple paragraphs in blockquotes.

### Nested Blockquotes
> This is the outer quote.
> 
> > This is a nested quote inside the outer quote.
> > It demonstrates the blockquote nesting feature.
> 
> Back to the outer quote level.

## Horizontal Rules

You can create horizontal rules to separate sections:

---

Above and below this text are horizontal rules created with three dashes.

***

This one was created with three asterisks.

## Mixed Content Example

Here's a practical example combining multiple elements:

### Building a Simple Web Server

To create a basic web server, you'll need to follow these steps:

1. **Install dependencies**
   ```bash
   pip install fastapi uvicorn
   ```

2. **Create the main application file** (`main.py`)
   ```python
   from fastapi import FastAPI
   
   app = FastAPI()
   
   @app.get("/")
   def read_root():
       return {"Hello": "World"}
   ```

3. **Run the server**
   ```bash
   uvicorn main:app --reload
   ```

The result should look like this:

![Example Server Output](/static/test.png)

> **Note:** This is just a basic example. In production, you'd want to add proper error handling, authentication, and other features.

## Special Characters and Escaping

Sometimes you need to display special markdown characters literally:

- Use backslash to escape: \*not italic\* 
- Display backticks: \`not code\`
- Show underscores: \_not\_italic\_

## Conclusion

This example demonstrates all the major markdown features supported by our blog system:

- ✅ YAML front matter with metadata
- ✅ Headers (H1-H6)
- ✅ Text formatting (bold, italic, strikethrough)
- ✅ Lists (ordered, unordered, nested)
- ✅ Links (internal and external)
- ✅ Images (markdown and HTML syntax)
- ✅ Code blocks with syntax highlighting
- ✅ Tables with formatting
- ✅ Blockquotes (simple and nested)
- ✅ Horizontal rules
- ✅ Special character escaping

Use this as a reference when creating your own blog posts. Happy writing! 🎉

---

*Published on August 2, 2024 | Example content for markdown demonstration*
