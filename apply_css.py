import re

# Read the file
with open('c:/Users/rodri/Downloads/IMG Jaguar/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update the Google Fonts Link
new_fonts = '<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Newsreader:ital,opsz,wght@0,6..72,200;0,6..72,300;0,6..72,400;0,6..72,500;1,6..72,200;1,6..72,300;1,6..72,400&family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">'
# The old link might be anything like <link href="https://fonts.googleapis.com... rel="stylesheet">
content = re.sub(r'<link href="https://fonts\.googleapis\.com[^>]+rel="stylesheet">', new_fonts, content)

# 2. Extract CSS
css_match = re.search(r'<style>(.*?)</style>', content, re.DOTALL)
if not css_match:
    print("Could not find style block")
    exit(1)

css = css_match.group(1)

# 3. Replace CSS Variables
replacements = {
    r'--color-primary:\s*#[0-9a-fA-F]+;': '--color-primary: #1c1917;',
    r'--color-primary-light:\s*#[0-9a-fA-F]+;': '--color-primary-light: #292524;',
    r'--color-primary-dark:\s*#[0-9a-fA-F]+;': '--color-primary-dark: #0c0a09;',
    r'--color-gold:\s*#[0-9a-fA-F]+;': '--color-gold: #9EA08F;',
    r'--color-gold-light:\s*#[0-9a-fA-F]+;': '--color-gold-light: #C3E354;',
    r'--color-gold-dark:\s*#[0-9a-fA-F]+;': '--color-gold-dark: #16a34a;',
    r'--color-earth:\s*#[0-9a-fA-F]+;': '--color-earth: #78716c;',
    r'--color-earth-light:\s*#[0-9a-fA-F]+;': '--color-earth-light: #EAE8DE;',
    r'--color-earth-dark:\s*#[0-9a-fA-F]+;': '--color-earth-dark: #57534e;',
    r'--color-sand:\s*#[0-9a-fA-F]+;': '--color-sand: #EAE8DE;',
    r'--color-sand-light:\s*#[0-9a-fA-F]+;': '--color-sand-light: #FBFCD4;',
    r'--color-cream:\s*#[0-9a-fA-F]+;': '--color-cream: #E6E3D6;',
    r'--color-dark:\s*#[0-9a-fA-F]+;': '--color-dark: #1c1917;',
    r'--color-dark-soft:\s*#[0-9a-fA-F]+;': '--color-dark-soft: #292524;',
    r'--color-text:\s*#[0-9a-fA-F]+;': '--color-text: #1c1917;',
    r'--color-text-light:\s*#[0-9a-fA-F]+;': '--color-text-light: #57534e;',
    
    # Fonts
    r"--font-display:\s*[^;]+;": "--font-display: 'Newsreader', serif;",
    r"--font-body:\s*[^;]+;": "--font-body: 'Instrument Sans', sans-serif;",
    r"--font-heading:\s*[^;]+;": "--font-heading: 'Newsreader', serif;",
    
    # Radii
    r'--radius-md:\s*[^;]+;': '--radius-md: 16px;',
    r'--radius-lg:\s*[^;]+;': '--radius-lg: 24px;',
    r'--radius-xl:\s*[^;]+;': '--radius-xl: 32px;',

    # Shadows
    r'--shadow-sm:\s*[^;]+;': '--shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);',
    r'--shadow-md:\s*[^;]+;': '--shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);',
    r'--shadow-lg:\s*[^;]+;': '--shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);',
    r'--shadow-xl:\s*[^;]+;': '--shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);',

    # Animations
    r'opacity 0\.8s cubic-bezier\(0\.4, 0, 0\.2, 1\)': 'opacity 1.2s cubic-bezier(0.22, 1, 0.36, 1)',
    r'transform 0\.8s cubic-bezier\(0\.4, 0, 0\.2, 1\)': 'transform 1.2s cubic-bezier(0.22, 1, 0.36, 1)',
    r'transform 0\.6s cubic-bezier\(0\.4, 0, 0\.2, 1\)': 'transform 0.8s cubic-bezier(0.22, 1, 0.36, 1)',
}

for pattern, replacement in replacements.items():
    css = re.sub(pattern, replacement, css)

# Button specific enhancements
css = re.sub(r'\.btn-primary\s*{([^}]+)}', r'.btn-primary {\1 box-shadow: 0 4px 14px 0 rgba(28,25,23,0.39); border-radius: 9999px; font-weight: 500; font-family: var(--font-body); }', css)
css = re.sub(r'background:\s*linear-gradient\([^)]+\)', r'background: var(--color-primary)', css)
css = css.replace('color: var(--color-primary-dark);', 'color: var(--color-cream);')

# Card specific enhancements
css = re.sub(r'\.animal-card\s*{([^}]+)}', r'.animal-card {\1 border: 1px solid rgba(28,25,23,0.1); }', css)

# Make Nav blur
css = re.sub(r'\.header\.scrolled\s*{([^}]+)}', r'.header.scrolled {\1 backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); background: rgba(230, 227, 214, 0.95); border-bottom: 1px solid rgba(28,25,23,0.1); }', css)
css = css.replace('background: rgba(13, 27, 18, 0.85);', '')

# Replace the style block
new_content = content[:css_match.start(1)] + css + content[css_match.end(1):]

with open('c:/Users/rodri/Downloads/IMG Jaguar/index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("CSS transformed successfully!")
