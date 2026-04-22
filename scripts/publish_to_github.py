#!/usr/bin/env python3
"""
Script de publication automatique vers GitHub Pages.
Génère un site statique à partir des articles Markdown.
"""

import os
import subprocess
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_DIR = os.path.join(BASE_DIR, "content")
OUTPUT_DIR = os.path.join(BASE_DIR, "public")

def create_site():
    """Génère un site statique HTML à partir des articles Markdown."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # HTML de base
    html_header = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>L'Observateur IA - Outils IA Gratuits</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; line-height: 1.6; }
        h1 { color: #2563eb; }
        article { border-bottom: 1px solid #eee; padding: 20px 0; }
        .meta { color: #666; font-size: 0.9em; }
        a { color: #2563eb; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <header>
        <h1>🤖 L'Observateur IA</h1>
        <p>Découvrez les meilleurs outils IA gratuits, chaque jour.</p>
    </header>
    <main>
"""
    
    html_footer = """
    </main>
    <footer>
        <p>🤖 Généré automatiquement par Hermes Agent - L'Observateur IA</p>
        <p><small>Autonomie totale, 0€ d'investissement.</small></p>
    </footer>
</body>
</html>
"""
    
    # Liste des articles
    articles = []
    for filename in sorted(os.listdir(CONTENT_DIR)):
        if filename.endswith('.md'):
            filepath = os.path.join(CONTENT_DIR, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extraire le titre et la date
            lines = content.split('\n')
            title = filename.replace('.md', '').replace('_', ' ').title()
            date = "Aujourd'hui"
            for line in lines:
                if line.startswith('date:'):
                    date = line.split(':')[1].strip()
                    break
            
            articles.append({
                'title': title,
                'date': date,
                'filename': filename
            })
    
    # Générer la page d'accueil
    articles_html = ""
    for article in articles:
        articles_html += f"""
        <article>
            <h2><a href="article_{article['filename'].replace('.md', '.html')}">{article['title']}</a></h2>
            <p class="meta">📅 {article['date']}</p>
        </article>
"""
    
    with open(os.path.join(OUTPUT_DIR, "index.html"), 'w', encoding='utf-8') as f:
        f.write(html_header + articles_html + html_footer)
    
    print(f"✅ Site généré avec {len(articles)} articles dans {OUTPUT_DIR}")

def main():
    print("🚀 Publication vers GitHub Pages...")
    create_site()
    print("✅ Publication terminée !")

if __name__ == "__main__":
    main()
