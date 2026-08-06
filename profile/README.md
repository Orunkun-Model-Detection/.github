# 🦴 Orunkun Model Detection

> Équipe dédiée à la compétition **RSNA Knee Abnormality Detection 2026** (Kaggle).

Nous construisons un pipeline **multimodal** qui combine des **IRM du genou (DICOM)** et le **texte des comptes-rendus radiologiques** pour détecter **12 anomalies cliniques** (binaires 0/1), évaluées par **macro-AUC ROC**.

## 🎯 Objectif

Détecter automatiquement 12 anomalies du genou à partir d'examens IRM :

| Catégorie | Anomalies |
|---|---|
| Ligaments | ACL, MCL |
| Ménisques | Medial Meniscus, Lateral Meniscus |
| Arthrose | Medial OA, Lateral OA, PF OA |
| Autres | Effusion, Synovitis, Baker's, Contusion, Fracture |

## 🗂️ Dépôts

| Dépôt | Rôle |
|---|---|
| [`rsna-knee-abnormality-detection`](https://github.com/Orunkun-Model-Detection/rsna-knee-abnormality-detection) | Pipeline principal (data → modèles → entraînement → inférence) |
| [`rsna-notebooks`](https://github.com/Orunkun-Model-Detection/rsna-notebooks) | Notebooks EDA et notebooks Kaggle de soumission |
| [`rsna-docs`](https://github.com/Orunkun-Model-Detection/rsna-docs) | Documentation, notes et roadmap |
| [`.github`](https://github.com/Orunkun-Model-Detection/.github) | Profil, templates et workflows partagés |

## 🚀 Démarrage rapide

```bash
git clone https://github.com/Orunkun-Model-Detection/rsna-knee-abnormality-detection.git
cd rsna-knee-abnormality-detection
make setup
```

## 📅 Chronologie

- **30 juillet 2026** — Début de la compétition
- **15 octobre 2026** — Deadline d'inscription / merge
- **22 octobre 2026** — Deadline de soumission finale
- **5 novembre 2026** — Deadline des obligations des gagnants

## 👥 Équipe

- **Martial Fossouo** (`rustnew`) — Lead / ML Engineer

---

*Organisation privée — ne pas partager les solutions.*
