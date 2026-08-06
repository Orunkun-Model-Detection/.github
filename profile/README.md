# 🦴 Orunkun Model Detection

> **Détection d'anomalies du genou par IRM — au service de la santé mondiale.**

Nous sommes une équipe d'ingénierie ML qui développe un système **multimodal** de
détection d'anomalies du genou à partir d'**IRM (DICOM)** et de **comptes-rendus
radiologiques**, dans le cadre de la compétition **RSNA Knee Abnormality Detection 2026**
(Kaggle). Nos modèles sont conçus en **Rust** pour garantir robustesse, performance et
fiabilité en production.

---

## 🌍 Pourquoi ce projet est important

Les pathologies du genou comptent parmi les problèmes musculo-squelettiques les plus
fréquents et les plus coûteux au monde. Pourtant, leur diagnostic repose sur des
spécialistes en nombre insuffisant.

### Le fardeau mondial des pathologies du genou

| Indicateur | Chiffre | Source |
|---|---|---|
| Personnes vivant avec une arthrose (toutes articulations) | **~528 millions** (+113 % depuis 1990) | OMS, *Osteoarthritis fact sheet*, 2023 (GBD 2019) |
| Cas d'**arthrose du genou** (articulation la plus touchée) | **365 millions** | Long H et al., *Arthritis Rheumatol* 2022 (GBD 2019) |
| Personnes > 55 ans parmi les atteints | **73 %** | OMS (GBD 2019) |
| Femmes parmi les atteints | **60 %** | OMS (GBD 2019) |
| Années vécues avec handicap (YLD) dues à l'arthrose | **~19 millions** | OMS, *Musculoskeletal health*, 2022 (GBD 2019) |
| Incidence annuelle des lésions du **LCA** | **68,6 / 100 000** personnes-années | Sanders et al., *Am J Sports Med* 2016 |
| Lésions des ménisques (population adulte) | **~12 %** | Duong et al., *JAMA* 2023 |
| Lésions méniscales à l'IRM (50–90 ans) | **19 % à 56 %** selon âge/sexe | Englund et al., *N Engl J Med* 2008 |

### Le problème : pénurie de radiologues et erreurs de diagnostic

- **Pénurie mondiale de radiologues**, particulièrement marquée aux États-Unis ;
  elle retarde les diagnostics et aggrave l'épuisement professionnel face à des
  charges de travail croissantes. *(Seah et al., Radiology 2025)*
- **Arriérés (backlogs) d'interprétation** des examens d'imagerie constatés à
  l'échelle mondiale. *(Omofoye et al., Clin Imaging 2024)*
- Les **fractures manquées** sont l'erreur diagnostique la plus fréquente en imagerie
  musculo-squelettique. *(Anderson et al., Clin Orthop Relat Res 2023)*
- Les **pays à faible revenu** signalent les pénuries de radiologues les plus critiques.
  *(Riaz et al., BMJ Glob Health 2021)*

### Pourquoi l'IRM ?

L'**IRM** est l'outil de dépistage **non invasif** le plus précis pour les lésions des
ménisques et du LCA, avec ~**85 % de précision** globale — l'alternative préférée à
l'arthroscopie diagnostique, qui comporte des risques chirurgicaux. *(Crawford et al.,
Br Med Bull 2007)*

> **Notre mission** : fournir un outil d'**aide au diagnostic** fiable qui assiste les
> radiologues, réduit les diagnostics manqués et améliore l'accès aux soins — partout
> dans le monde, y compris dans les régions où les spécialistes manquent.

---

## 🎯 Le défi technique

Détecter **12 anomalies cliniques** (binaires 0/1) à partir d'examens IRM du genou :

| Catégorie | Anomalies |
|---|---|
| Ligaments | ACL, MCL |
| Ménisques | Medial Meniscus, Lateral Meniscus |
| Arthrose | Medial OA, Lateral OA, PF OA |
| Autres | Effusion, Synovitis, Baker's, Contusion, Fracture |

- **Modalités** : IRM DICOM (plans sagittal / coronal / axial) **+** texte des rapports radiologiques (12 langues)
- **Métrique** : **macro-AUC ROC** sur les 12 cibles
- **Données** : > 5 000 examens, 16 sites, 5 continents, ~570 Go

---

## ⚙️ Notre approche technique

### Modèles en Rust pour une robustesse maximale

Nous implémentons nos modèles en **Rust** pour des raisons fondamentales de fiabilité :

- **Sécurité mémoire** : le système de possession (ownership) de Rust élimine les
  erreurs de mémoire (déréférencement nul, fuites, courses de données) à la compilation —
  critique pour un outil médical.
- **Performance** : exécution native sans garbage collector, idéale pour l'inférence
  temps réel et les contraintes de la compétition (≤ 9 h sur Kaggle).
- **Fiabilité** : zéro panique en production, gestion d'erreurs explicite (`Result`),
  reproductibilité stricte.
- **Déploiement** : binaires autonomes, faciles à intégrer dans des pipelines de
  production et des environnements contraints.

L'écosystème Python est utilisé pour la **recherche, l'EDA et l'orchestration**, tandis
que les **modèles et l'inférence** sont implémentés en Rust (voir
[`rsna-knee-abnormality-detection/docs/rust.md`](https://github.com/Orunkun-Model-Detection/rsna-knee-abnormality-detection/blob/main/docs/rust.md)).

### 🏗️ Architecture complète

```mermaid
flowchart TB
    subgraph INPUT["📥 Données (Kaggle)"]
        DICOM["IRM DICOM<br/>train_series/ · sagittal / coronal / axial"]
        CSV["Métadonnées<br/>train.csv · train_series.csv"]
        REPORTS["Rapports radiologiques<br/>texte multilingue (12 langues)"]
    end

    subgraph PY["🐍 Couche Python — recherche & orchestration"]
        EDA["EDA & visualisation<br/>rsna-notebooks"]
        PRE["Préprocessing<br/>windowing · resize · normalize"]
        DS["Dataset PyTorch<br/>volumes + rapports"]
        ORCH["Orchestration<br/>configs · Makefile · soumission"]
    end

    subgraph RS["🦀 Couche Rust — modèles & inférence"]
        VISION["Backbone vision<br/>CNN 3D / ViT"]
        TEXT["Encodeur texte<br/>tokenizers"]
        FUSION["Fusion multimodale<br/>concat / cross-attention"]
        HEAD["Tête de classification<br/>12 cibles"]
        INF["Inférence<br/>ensemble · TTA · binaire autonome"]
    end

    subgraph OUT["📤 Sortie"]
        SUB["submission.csv<br/>12 scores 0–1 par étude"]
        EVAL["Évaluation<br/>macro-AUC ROC"]
    end

    DICOM --> PRE
    CSV --> PRE
    REPORTS --> DS
    PRE --> DS
    DS --> VISION
    REPORTS --> TEXT
    VISION --> FUSION
    TEXT --> FUSION
    FUSION --> HEAD
    HEAD --> INF
    INF --> SUB
    SUB --> EVAL
    EDA -.-> PRE
    ORCH -.-> INF
```

---

## 🗂️ Dépôts

| Dépôt | Rôle |
|---|---|
| [`rsna-knee-abnormality-detection`](https://github.com/Orunkun-Model-Detection/rsna-knee-abnormality-detection) | Pipeline principal (data → modèles Rust → entraînement → inférence) |
| [`rsna-notebooks`](https://github.com/Orunkun-Model-Detection/rsna-notebooks) | Notebooks EDA et notebooks Kaggle de soumission |
| [`rsna-docs`](https://github.com/Orunkun-Model-Detection/rsna-docs) | Documentation, notes et roadmap |
| [`.github`](https://github.com/Orunkun-Model-Detection/.github) | Profil, templates et workflows partagés |

---

## 🚀 Démarrage rapide

```bash
git clone https://github.com/Orunkun-Model-Detection/rsna-knee-abnormality-detection.git
cd rsna-knee-abnormality-detection
make setup
```

---

## 📅 Chronologie

- **30 juillet 2026** — Début de la compétition
- **15 octobre 2026** — Deadline d'inscription / merge
- **22 octobre 2026** — Deadline de soumission finale
- **5 novembre 2026** — Deadline des obligations des gagnants

---

## 👥 Équipe

- **Martial Fossouo** (`rustnew`) — Lead / ML Engineer

---

## 📚 Références clés

- OMS — *Osteoarthritis* : https://www.who.int/news-room/fact-sheets/detail/osteoarthritis
- OMS — *Musculoskeletal health* : https://www.who.int/news-room/fact-sheets/detail/musculoskeletal-conditions
- Long H et al., *Arthritis Rheumatol* 2022 — arthrose du genou (GBD 2019)
- Sanders et al., *Am J Sports Med* 2016 — incidence LCA (PMID 26920430)
- Duong et al., *JAMA* 2023 — lésions méniscales (PMID 37874571)
- Englund et al., *N Engl J Med* 2008 — prévalence IRM ménisques (PMID 18784100)
- Crawford et al., *Br Med Bull* 2007 — précision IRM (PMID 17785279)
- Seah et al., *Radiology* 2025 — pénurie de radiologues (PMID 40728403)
- Omofoye et al., *Clin Imaging* 2024 — arriérés d'interprétation (PMID 38070475)
- Anderson et al., *Clin Orthop Relat Res* 2023 — fractures manquées (PMID 36083847)
- Riaz et al., *BMJ Glob Health* 2021 — pénurie dans les pays à faible revenu

---

*Organisation privée — ne pas partager les solutions.*
