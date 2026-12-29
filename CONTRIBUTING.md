# Contribuer à cimetiereTECH

Vous pouvez contribuer sans écrire de code. Une correction de date, une formulation plus précise ou une source plus précise est déjà utile.

## Signaler une erreur ou proposer un produit

[Ouvrez un signalement](https://github.com/profduweb/cimetiereTECH/issues/new) en indiquant, si possible, les éléments suivants.

- Entreprise et nom officiel du produit, sans traduire son nom.
- Nature de l’événement, par exemple arrêt des ventes, fermeture, retrait régional ou fin de support.
- Date de lancement et date de fin, avec la précision réellement documentée.
- Lien vers une annonce officielle, une page d’assistance ou une autre source fiable.
- Description en français rédigée avec vos propres mots. Si deux sources se contredisent, joignez les deux et expliquez la divergence.

Pour un problème d’affichage, précisez le navigateur, la taille d’écran, les étapes pour reproduire le problème et le résultat attendu. Masquez les données personnelles des captures.

## Modifier le projet

1. [Créez votre copie du dépôt](https://github.com/profduweb/cimetiereTECH/fork) et travaillez sur une branche dédiée.
2. Recherchez les doublons et gardez les modifications centrées sur un seul sujet.
3. Testez localement la recherche, les filtres et l’ouverture des fiches concernées. Pour un changement visuel, vérifiez aussi le rendu mobile et la navigation au clavier.
4. Ouvrez une [pull request](https://github.com/profduweb/cimetiereTECH/compare) vers `main`. Résumez les changements, les sources et les vérifications effectuées.

## Ajouter une fiche au catalogue

Modifiez `meta.json`, un tableau JSON en UTF-8. Voici un exemple fictif de structure à adapter.

```json
{
  "compagnie": "Exemple",
  "nom": "Example Player",
  "debut": "2012",
  "fin": "2021-06-30",
  "types": ["application"],
  "statut": "Fin de support",
  "description": "Le lecteur reste utilisable hors ligne après la fin des mises à jour.",
  "motif": "",
  "site": "Assistance Exemple",
  "credit": "Assistance Exemple",
  "source": "https://example.org/",
  "fiche": "https://example.org/fin-du-support",
  "image": "",
  "references": []
}
```

Utilisez `AAAA`, `AAAA-MM` ou `AAAA-MM-JJ`. Laissez une chaîne vide si la date est inconnue. Conservez les champs propres à chaque fiche, notamment les identifiants de modèles et de matériel.

Ouvrez `index.html` et utilisez « Ouvrir un autre meta.json » pour tester vos données. Cette action ne modifie pas la copie embarquée. Pour une contribution portant sur les données seules, proposez uniquement le changement dans `meta.json`. La personne qui intègre la contribution devra synchroniser la copie embarquée dans `index.html` avant publication.

## Droits et attribution

En proposant votre travail original, vous acceptez sa diffusion selon les conditions de [LICENSE](LICENSE) applicables à chaque élément. Vous conservez vos droits d’auteur. Pour un élément tiers, précisez sa provenance, sa licence et les modifications effectuées. Un lien vers une page publique ne suffit pas à autoriser la reproduction de son texte ou de ses images.

## Correction, attribution ou retrait

[Ouvrez une demande](https://github.com/profduweb/cimetiereTECH/issues/new?template=correction-retrait.md) en précisant le produit, le passage visé et la modification souhaitée. Pour une série, indiquez la source commune. Le formulaire est public. Pour une notification formelle de droit d’auteur, voir la [procédure de GitHub](https://docs.github.com/fr/site-policy/content-removal-policies/dmca-takedown-policy).

Lors de l’examen, vérifier la source et les conditions applicables, corriger ou retirer les éléments concernés, puis expliquer la suite donnée dans la demande. Vérifier aussi les références historiques du bloc `extras` et les éventuels fichiers associés. Une modification de la version courante laisse les anciennes versions dans l’historique Git.

## Mise à jour du catalogue

Rédigez une notice originale à partir de faits vérifiables. Consultez [SOURCES.md](SOURCES.md) avant tout import. Renseignez `credit` et, pour Killed by AI, `licence_source` avec le lien CC BY 4.0. Conservez les avis applicables. Pour intégrer les changements, lancez `python3 scripts/synchroniser.py` depuis la racine avec Python 3.9 ou plus récent. Vérifiez la fiche et son export, puis incluez les deux fichiers synchronisés dans le commit.
