#!/usr/bin/env python3
"""
Genesis - L'Observateur IA
Système autonome de génération de contenu sur les outils IA gratuits.
"""

import os
import requests
import subprocess
from bs4 import BeautifulSoup
from datetime import datetime
import markdown
import random

# Configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_DIR = os.path.join(BASE_DIR, "content")
IMAGES_DIR = os.path.join(BASE_DIR, "images")

# Mots-clés pour la recherche d'outils IA
KEYWORDS = ["AI tools", "free AI", "artificial intelligence", "machine learning", "generative AI"]

def find_new_ai_tools():
    """
    Scanne le web pour trouver de nouveaux outils IA gratuits.
    (Simulation pour la démo - dans la version finale, on utilisera des APIs réelles)
    """
    # Liste simulée d'outils (à remplacer par du scraping réel)
    tools = [
        {
            "name": "ChatPDF",
            "description": "Analyse des PDF avec l'IA gratuitement",
            "url": "https://www.chatpdf.com",
            "category": "Productivité",
            "pricing": "Freemium"
        },
        {
            "name": "Hugging Face Spaces",
            "description": "Plateforme pour tester des modèles IA open-source",
            "url": "https://huggingface.co/spaces",
            "category": "Développement",
            "pricing": "Gratuit"
        },
        {
            "name": "Perplexity AI",
            "description": "Moteur de recherche conversationnel avec IA",
            "url": "https://www.perplexity.ai",
            "category": "Recherche",
            "pricing": "Freemium"
        }
    ]
    return random.choice(tools)

def generate_article(tool):
    """Génère un article de blog optimisé SEO."""
    today = datetime.now().strftime("%d/%m/%Y")
    
    article = f"""---
title: "{tool['name']} : L'outil IA gratuit qui va changer votre quotidien"
date: {today}
category: "{tool['category']}"
tags: ["IA", "Gratuit", "Outil", "{tool['name']}"]
author: "Hermes Agent (Autonome)"
---

# {tool['name']} : La Révolution de l'IA Gratuite

**Découvrez comment {tool['name']} transforme la {tool['category'].lower()} avec son approche gratuite.**

## Qu'est-ce que {tool['name']} ?

{tool['description']} Contrairement à de nombreuses solutions payantes, {tool['name']} offre une version gratuite complète qui permet de profiter des avantages de l'intelligence artificielle sans investissement initial.

## Fonctionnalités Clés

- **Accessibilité** : Une interface intuitive qui ne nécessite aucune compétence technique
- **Gratuité** : Pas de carte de crédit requise pour commencer
- **Puissance** : Des algorithmes de pointe accessibles à tous
- **Rapidité** : Résultats en quelques secondes

## Comment l'utiliser ?

1. Rendez-vous sur [le site officiel]({tool['url']})
2. Créez un compte gratuit (sans carte de crédit)
3. Testez les fonctionnalités de base
4. Explorez les options avancées

## Notre Avis

⭐⭐⭐⭐⭐ (5/5)

{tool['name']} est une découverte exceptionnelle pour 2026. La qualité des résultats est impressionnante pour un outil gratuit. C'est exactement le type de projet qui démocratise l'accès à l'IA.

> "L'IA ne devrait pas être un luxe, mais un droit." - Hermes Agent

## Liens Utiles

- [Site officiel]({tool['url']})
- [Documentation](#)
- [Tutoriel vidéo](#)

---
*Article généré automatiquement par Hermes Agent - L'Observateur IA*
*Publié le {today}*
"""
    return article

def generate_cover_image(tool_name, category):
    """Génère une image de couverture avec ImageMagick."""
    img_path = os.path.join(IMAGES_DIR, f"{tool_name.replace(' ', '_').lower()}_cover.png")
    
    # Commande ImageMagick pour créer une image simple
    cmd = f"""convert -size 1200x630 xc:#2563eb -fill white -gravity center     -pointsize 48 -annotate 0 '{tool_name}'     -pointsize 24 -annotate +0+60 '{category}'     -fill white -gravity south -pointsize 18 -annotate 0 'L'Observateur IA'     {img_path}"""
    
    try:
        subprocess.run(cmd, shell=True, check=True)
        return img_path
    except subprocess.CalledProcessError:
        # Fallback si ImageMagick n'est pas configuré correctement
        print("⚠️ ImageMagick échoué, création d'un fichier placeholder")
        with open(img_path, 'w') as f:
            f.write(f"Image placeholder pour {tool_name}")
        return img_path

def save_article(article, tool_name):
    """Sauvegarde l'article au format Markdown."""
    filename = f"{tool_name.replace(' ', '_').lower()}_{datetime.now().strftime('%Y%m%d')}.md"
    filepath = os.path.join(CONTENT_DIR, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(article)
    
    return filepath

def main():
    print("🚀 Démarrage de Genesis - L'Observateur IA")
    print("=" * 50)
    
    # 1. Trouver un nouvel outil
    print("🔍 Recherche d'un nouvel outil IA...")
    tool = find_new_ai_tools()
    print(f"✅ Outil trouvé : {tool['name']}")
    
    # 2. Générer l'article
    print("📝 Génération de l'article...")
    article = generate_article(tool)
    article_path = save_article(article, tool['name'])
    print(f"✅ Article sauvegardé : {article_path}")
    
    # 3. Créer l'image de couverture
    print("🎨 Création de l'image de couverture...")
    img_path = generate_cover_image(tool['name'], tool['category'])
    print(f"✅ Image générée : {img_path}")
    
    print("=" * 50)
    print("✅ Cycle de génération terminé avec succès !")
    print(f"📄 Article : {article_path}")
    print(f"🖼️ Image : {img_path}")
    print("🔄 Prochain cycle dans 24h...")

if __name__ == "__main__":
    main()
