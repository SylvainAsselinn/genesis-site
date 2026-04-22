# Genesis - L'Observateur IA

Système autonome de génération de contenu sur les outils IA gratuits.

## Fonctionnement

1. **Scan du web** : Recherche de nouveaux outils IA gratuits
2. **Génération d'article** : Création d'un article optimisé SEO
3. **Création d'image** : Génération d'une image de couverture avec ImageMagick
4. **Publication** : Ajout au site statique
5. **Automatisation** : Cronjob quotidien

## Commandes

```bash
# Lancer une génération manuelle
python3 ~/.hermes/projects/genesis/scripts/generate_content.py

# Voir les logs
tail -f ~/.hermes/logs/genesis.log
```

## Prochaines étapes

- [ ] Intégration avec une API de recherche réelle
- [ ] Configuration de GitHub Pages pour l'hébergement
- [ ] Ajout de liens d'affiliation
- [ ] Configuration des cronjobs
