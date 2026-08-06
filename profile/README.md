# 🦴 Orunkun Model Detection

> **Knee abnormality detection from MRI — serving global health.**

We are an ML engineering team building a **multimodal** system that detects knee
abnormalities from **MRI (DICOM)** and **radiology reports**, for the **RSNA Knee
Abnormality Detection 2026** competition (Kaggle). Our models are engineered in
**Rust** to guarantee robustness, performance, and reliability in production.

---

## 🌍 Why this project matters

Knee pathologies are among the most frequent and costly musculoskeletal problems in
the world. Yet their diagnosis relies on specialists who are in short supply.

### The global burden of knee pathologies

| Indicator | Figure | Source |
|---|---|---|
| People living with osteoarthritis (all joints) | **~528 million** (+113 % since 1990) | WHO, *Osteoarthritis fact sheet*, 2023 (GBD 2019) |
| **Knee osteoarthritis** cases (most affected joint) | **365 million** | Long H et al., *Arthritis Rheumatol* 2022 (GBD 2019) |
| People > 55 years among those affected | **73 %** | WHO (GBD 2019) |
| Women among those affected | **60 %** | WHO (GBD 2019) |
| Years lived with disability (YLD) due to osteoarthritis | **~19 million** | WHO, *Musculoskeletal health*, 2022 (GBD 2019) |
| Annual incidence of **ACL** injuries | **68.6 / 100,000** person-years | Sanders et al., *Am J Sports Med* 2016 |
| Meniscus injuries (adult population) | **~12 %** | Duong et al., *JAMA* 2023 |
| Meniscal lesions on MRI (50–90 years) | **19 % to 56 %** by age/sex | Englund et al., *N Engl J Med* 2008 |

### The problem: radiologist shortage and diagnostic errors

- **Global radiologist shortage**, particularly acute in the United States; it delays
  diagnoses and worsens burnout amid growing workloads. *(Seah et al., Radiology 2025)*
- **Interpretation backlogs** in imaging observed worldwide. *(Omofoye et al., Clin
  Imaging 2024)*
- **Missed fractures** are the most frequent diagnostic error in musculoskeletal
  imaging. *(Anderson et al., Clin Orthop Relat Res 2023)*
- **Low-income countries** report the most critical radiologist shortages.
  *(Riaz et al., BMJ Glob Health 2021)*

### Why MRI?

**MRI** is the most accurate **non-invasive** screening tool for meniscal and ACL
lesions, with ~**85 % overall accuracy** — the preferred alternative to diagnostic
arthroscopy, which carries surgical risks. *(Crawford et al., Br Med Bull 2007)*

> **Our mission**: to provide a reliable **diagnostic aid** that assists radiologists,
> reduces missed diagnoses, and improves access to care — worldwide, including in
> regions where specialists are scarce.

---

## 🎯 The technical challenge

Detect **12 clinical abnormalities** (binary 0/1) from knee MRI exams:

| Category | Abnormalities |
|---|---|
| Ligaments | ACL, MCL |
| Menisci | Medial Meniscus, Lateral Meniscus |
| Osteoarthritis | Medial OA, Lateral OA, PF OA |
| Other | Effusion, Synovitis, Baker's, Contusion, Fracture |

- **Modalities**: MRI DICOM (sagittal / coronal / axial planes) **+** radiology report text (12 languages)
- **Metric**: **macro-AUC ROC** over the 12 targets
- **Data**: > 5,000 exams, 16 sites, 5 continents, ~570 GB

---

## ⚙️ Our technical approach

### Models in Rust for maximum robustness

We implement our models in **Rust** for fundamental reliability reasons:

- **Memory safety**: Rust's ownership system eliminates memory errors (null
  dereferences, leaks, data races) at compile time — critical for a medical tool.
- **Performance**: native execution without a garbage collector, ideal for real-time
  inference and the competition constraints (≤ 9 h on Kaggle).
- **Reliability**: zero panics in production, explicit error handling (`Result`),
  strict reproducibility.
- **Deployment**: self-contained binaries, easy to integrate into production pipelines
  and constrained environments.

The Python ecosystem is used for **research, EDA, and orchestration**, while the
**models and inference** are implemented in Rust (see
[`rsna-knee-abnormality-detection/docs/rust.md`](https://github.com/Orunkun-Model-Detection/rsna-knee-abnormality-detection/blob/main/docs/rust.md)).

### 🏗️ Complete architecture

```mermaid
flowchart TB
    subgraph INPUT["📥 Data (Kaggle)"]
        DICOM["MRI DICOM<br/>train_series/ · sagittal / coronal / axial"]
        CSV["Metadata<br/>train.csv · train_series.csv"]
        REPORTS["Radiology reports<br/>multilingual text (12 languages)"]
    end

    subgraph PY["🐍 Python layer — research & orchestration"]
        EDA["EDA & visualization<br/>rsna-notebooks"]
        PRE["Preprocessing<br/>windowing · resize · normalize"]
        DS["PyTorch Dataset<br/>volumes + reports"]
        ORCH["Orchestration<br/>configs · Makefile · submission"]
    end

    subgraph RS["🦀 Rust layer — models & inference"]
        VISION["Vision backbone<br/>3D CNN / ViT"]
        TEXT["Text encoder<br/>tokenizers"]
        FUSION["Multimodal fusion<br/>concat / cross-attention"]
        HEAD["Classification head<br/>12 targets"]
        INF["Inference<br/>ensemble · TTA · standalone binary"]
    end

    subgraph OUT["📤 Output"]
        SUB["submission.csv<br/>12 scores 0–1 per study"]
        EVAL["Evaluation<br/>macro-AUC ROC"]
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

## 🗂️ Repositories

| Repository | Role |
|---|---|
| [`rsna-knee-abnormality-detection`](https://github.com/Orunkun-Model-Detection/rsna-knee-abnormality-detection) | Main pipeline (data → Rust models → training → inference) |
| [`rsna-notebooks`](https://github.com/Orunkun-Model-Detection/rsna-notebooks) | EDA notebooks and Kaggle submission notebooks |
| [`rsna-docs`](https://github.com/Orunkun-Model-Detection/rsna-docs) | Documentation, notes and roadmap |
| [`.github`](https://github.com/Orunkun-Model-Detection/.github) | Profile, templates and shared workflows |

---

## 🚀 Quick start

```bash
git clone https://github.com/Orunkun-Model-Detection/rsna-knee-abnormality-detection.git
cd rsna-knee-abnormality-detection
make setup
```

---

## 📅 Timeline

- **July 30, 2026** — Competition start
- **October 15, 2026** — Entry / team merger deadline
- **October 22, 2026** — Final submission deadline
- **November 5, 2026** — Winners' requirements deadline

---

## 👥 Team

- **Martial Fossouo** (`rustnew`) — Lead / ML Engineer

---

## 📚 Key references

- WHO — *Osteoarthritis*: https://www.who.int/news-room/fact-sheets/detail/osteoarthritis
- WHO — *Musculoskeletal health*: https://www.who.int/news-room/fact-sheets/detail/musculoskeletal-conditions
- Long H et al., *Arthritis Rheumatol* 2022 — knee osteoarthritis (GBD 2019)
- Sanders et al., *Am J Sports Med* 2016 — ACL incidence (PMID 26920430)
- Duong et al., *JAMA* 2023 — meniscus injuries (PMID 37874571)
- Englund et al., *N Engl J Med* 2008 — MRI meniscus prevalence (PMID 18784100)
- Crawford et al., *Br Med Bull* 2007 — MRI accuracy (PMID 17785279)
- Seah et al., *Radiology* 2025 — radiologist shortage (PMID 40728403)
- Omofoye et al., *Clin Imaging* 2024 — interpretation backlogs (PMID 38070475)
- Anderson et al., *Clin Orthop Relat Res* 2023 — missed fractures (PMID 36083847)
- Riaz et al., *BMJ Glob Health* 2021 — shortage in low-income countries

---

## 📄 License

This project is licensed under the
[Creative Commons Attribution-NonCommercial 4.0 International (CC-BY-NC 4.0)](LICENSE),
in line with the competition's winners' license requirement and the non-commercial
nature of this medical research project. The competition data is governed by the
[MIRA license](http://rsna.org/mira-license).

---

*Private organization — do not share solutions.*
