# TP1 – Python, Data Analysis & Web APIs

## Présentation

Ce dépôt contient les travaux pratiques du TP1, initialement réalisés dans un notebook Jupyter (`.ipynb`), puis convertis au format R Markdown (`.Rmd`).

L'objectif est de mettre en pratique les fondamentaux de Python, la manipulation de données et l'interaction avec des API web pour collecter et exploiter des données.

## Structure du dépôt

| Fichier | Description |
|---|---|
| `TP1_student.ipynb` | Notebook Jupyter original contenant les exercices. |
| `TP1_student.Rmd` | Version R Markdown intégrant des blocs de code Python. |
| `TP1_student.html` | Version HTML générée à partir du document R Markdown. |

## Technologies utilisées

- **Python 3.10** : langage de programmation.
- **R Markdown** : rédaction et présentation des travaux pratiques.
- **RStudio** : environnement de développement.
- **Reticulate** : intégration de Python dans R Markdown.
- **Pandas** : manipulation et analyse des données.
- **NumPy** : calcul numérique.
- **Matplotlib** : visualisation des données.
- **SciPy** : calcul scientifique.
- **Requests** : interaction avec les API web.
- **Open-Meteo API** : récupération de données météorologiques historiques.

## Installation et configuration

### 1. Installer les packages R

Dans la console RStudio :

```r
install.packages(c("rmarkdown", "knitr", "reticulate"))
```

### 2. Installer et configurer Python

Installer Miniconda :

```r
reticulate::install_miniconda()
```

Créer un environnement Python :

```r
reticulate::conda_create(
  envname = "r-reticulate",
  packages = c("python=3.10", "numpy"),
  channel = "conda-forge"
)
```

### 3. Installer les bibliothèques Python

```r
reticulate::py_install(
  packages = c(
    "requests",
    "pandas",
    "matplotlib",
    "scipy"
  ),
  envname = "r-reticulate"
)
```

## Exécution du projet

Ouvrir `TP1_student.Rmd` dans RStudio.

Le document utilise l'environnement Python configuré avec Reticulate.

Pour générer le document HTML :

1. Ouvrir le fichier R Markdown.
2. Cliquer sur **Knit**.
3. Le fichier `TP1_student.html` sera généré.

## Exemple d'application : données météorologiques

Le TP comprend notamment une application de l'API Open-Meteo permettant de récupérer des données météorologiques historiques, notamment :

- Température maximale journalière ;
- Température minimale journalière ;
- Précipitations journalières.

Documentation de l'API : https://open-meteo.com/en/docs/historical-weather-api

## Auteur

**COMPAORE Mohamadi Bassirou**

Élève Ingénieur Statisticien Économiste (ISE)  
ENSAE de Dakar

---
*Projet réalisé dans le cadre des travaux pratiques de webscraping.*
