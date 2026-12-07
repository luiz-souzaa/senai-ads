<div align="center">

# 🎓 SENAI ADS

**Systems Analysis and Development — studies, exercises and projects**

[![English](https://img.shields.io/badge/English-selected-blue?style=for-the-badge)](./README.md)
[![Português](https://img.shields.io/badge/Portugu%C3%AAs-clique%20aqui-lightgrey?style=for-the-badge)](./README.pt-BR.md)

![Course](https://img.shields.io/badge/course-Systems%20Analysis%20%26%20Development-blue)
![Institution](https://img.shields.io/badge/SENAI-2026-red)
![Status](https://img.shields.io/badge/status-active-brightgreen)

</div>

---

## 📖 About

Central repository for everything I produce during the **Systems Analysis and Development (ADS)** course at **SENAI**: class activities, diagrams, scripts, database models, web pages and back-end projects, organized by semester and subject.

Some larger projects live in their own repositories and are linked here as **Git submodules**.

## 🗂️ Repository structure

```text
senai-ads/
├── 1° Semestre - 2026/
│   ├── Sistemas Operacionais (SO)
│   ├── Levantamento de Requisitos (LR)
│   ├── Arquitetura de Redes e IoT (ARI)
│   └── Lógica de Programação e Algoritmo (LPA)
├── 2° Semestre - 2026/
│   ├── Banco de Dados (BD)
│   ├── Linguagem de Marcação (LM)
│   ├── Projeto Back-End (PBE1)
│   ├── Projetos de Software (PS1)
│   └── Cursos Transversais
├── Certificados - Cursos Transversais/
└── .gitmodules
```

## 📚 Contents

### 1st Semester — 2026

| Subject | What's inside | Tools / Tech |
|---|---|---|
| [Operating Systems (SO)](./1%C2%B0%20Semestre%20-%202026/Sistemas%20Operacionais%20-%20SO%20%28Prof.%20Felipe%20Oliveira%29) | Windows installation guide, `.bat` automation scripts, folder sharing, real hacking case studies, "Server Rescue" mission | Windows, Batch |
| [Requirements Analysis (LR)](./1%C2%B0%20Semestre%20-%202026/Levantamento%20de%20Requisitos%20-%20LR%20%28Prof.%20Felipe%20Oliveira%29) | Client interview case, "System 2.0", app-screen brainstorming | Requirements elicitation |
| [Network Architecture & IoT (ARI)](./1%C2%B0%20Semestre%20-%202026/Arquitetura%20de%20Redes%20e%20IoT%20-%20ARI%20%28Prof.%20Andreza%20Quintas%29) | Internet history & backbones, protocols, ports, IPv4/IPv6, OSI presentation layer, Arduino (LED sequences, traffic light) | Networking, Arduino |
| [Programming Logic & Algorithms (LPA)](./1%C2%B0%20Semestre%20-%202026/L%C3%B3gica%20de%20Programa%C3%A7%C3%A3o%20e%20Algoritmo%20-%20LPA%20%28Prof.%20Andreza%20Quintas%29) | Flowcharts, logical operators, Python exercises, Git & GitHub activity | LucidChart, Python, VS Code, Git |

### 2nd Semester — 2026

| Subject | What's inside | Tools / Tech |
|---|---|---|
| [Databases (BD)](./2%C2%B0%20Semestre%20-%202026/Banco%20de%20Dados%20-%20BD%20%28Prof.%20Felipe%20Oliveira%29) | DBMS research, Laragon setup, ER models (MER/DER), normalization, DDL, *Focinho & Bico Vet* database | MySQL, Laragon, SQL |
| [Markup Languages (LM)](./2%C2%B0%20Semestre%20-%202026/Linguagem%20de%20Marca%C3%A7%C3%A3o%20-%20LM%20%28Prof.%20Felipe%20Oliveira%29) | Low/mid-fidelity wireframes, résumé page, media and multi-page site | HTML, wireframing |
| [Back-End Project (PBE1)](./2%C2%B0%20Semestre%20-%202026/Projeto%20Back-End%20-%20PBE1%20%28Prof.Andreza%20Quintas%29) | OOP, UML, encapsulation/inheritance/polymorphism, PHP drills, HTTP GET/POST, Laravel research, team projects | PHP, Laravel, Git |
| [Software Projects (PS1)](./2%C2%B0%20Semestre%20-%202026/Projetos%20de%20Software%20-%20PS1%20%28Prof.%20Andreza%20Quintas%29) | SoftVision, CI/CD, agile vs. classic methodologies | CI/CD, project management |
| [Cross-disciplinary Courses](./2%C2%B0%20Semestre%20-%202026/Cursos%20Transversais) | Excel with AI (4 activities), Marketing with AI (final project) | Excel, AI tools |

### 🔗 Standalone projects (submodules)

| Project | Description | Repository |
|---|---|---|
| Telefone sem Fio (PBE1 · Activity 7) | PHP / OOP activity | [luiz-souzaa/telefone-sem-fio](https://github.com/luiz-souzaa/telefone-sem-fio) |
| LogisExpress (PBE1 · Activity 10) | Logistics system built with Laravel | [luiz-souzaa/LogisExpress](https://github.com/luiz-souzaa/LogisExpress) |
| my.gym (PBE1 · Activity 11) | Gym management system, team project (Laravel, Figma wireframe, Trello board) | [jadl-studios/my.gym](https://github.com/jadl-studios/my.gym) |

### 🏅 Certificates

Transversal-course certificates (circular economy, workplace safety, cybersecurity, AI ethics, Excel, compliance and more) are in [Certificados - Cursos Transversais](./Certificados%20-%20Cursos%20Transversais).

## 🚀 Getting started

This repository uses **submodules**. To clone everything:

```bash
git clone --recurse-submodules https://github.com/luiz-souzaa/senai-ads.git
```

Already cloned without them?

```bash
git submodule update --init --recursive
```

## 🛠️ Technologies

`Python` · `PHP` · `Laravel` · `HTML` · `SQL / MySQL` · `Arduino` · `Batch` · `Git & GitHub` · `LucidChart` · `Figma` · `Trello` · `Excel`

## 👤 Author

**Luiz Fernando de Souza**
GitHub: [@luiz-souzaa](https://github.com/luiz-souzaa)

---

<div align="center">Made with 💙 while learning at SENAI</div>
