# 📋 Modèles de Journaling & Suivi d'Habitudes (Checklist)

> **Banque de références visuelles et modèles d'inspiration pour le suivi d'habitudes, le Bullet Journal et le traçage d'humeur annuel (Year in Pixels)**.

---

## 🎯 Contenu & Rôle du Dossier

Ce dossier contient des maquettes et exemples visuels de carnets de suivi personnel utilisés comme base de conception UX/UI pour le projet d'application mobile **`Habit_Tracker`** :
- **`1.png`** : Page de garde personnalisée (*"This journal belongs to..."*).
- **`2.png`** : Grille annuelle **"Rate My Day" (Year in Pixels)** :
  - Matrice des 12 mois de l'année (colonnes J à D) sur 31 jours (lignes 1 à 31).
  - Échelle colorimétrique de ressenti quotidien (Vert foncé = *Excellent*, Vert clair = *Good*, Jaune = *Okay*, Violet = *Bad*, Corail/Rouge = *Horrible*).
- **`3.png` à `7.png`** : Variantes de tableaux hebdomadaires, suivi des objectifs mensuels, routines du matin/soir et baromètres d'énergie.

---

## 🏗️ Structure du Dossier

```
Checklist/
├── 1.png                      # Modèle de page de garde
├── 2.png                      # Modèle "Rate My Day" (Year in Pixels 365 jours)
├── 3.png - 7.png              # Modèles de grilles de suivi d'habitudes
└── README.md                  # Documentation de référence
```

---

## 🤖 Guide de Reprise pour une IA

Si vous devez adapter ces concepts dans une application (ex: dans `Habit_Tracker`) :
1. **Composant "Year in Pixels" (Matrice SVG)** :
   - Développer un composant React / React Native générant une grille de $12 \times 31$ carrés colorés selon la valeur d'humeur enregistrée dans la base SQLite locale.
2. **Export PDF Imprimable** :
   - Créer un script de génération PDF vectoriel à l'échelle A4/A5 permettant aux utilisateurs d'imprimer leur propre carnet de suivi physique.
