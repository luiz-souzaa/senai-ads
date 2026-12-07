<div align="center">

# 🎓 SENAI ADS

**Análise e Desenvolvimento de Sistemas — estudos, exercícios e projetos**

[![English](https://img.shields.io/badge/English-click%20here-lightgrey?style=for-the-badge)](./README.md)
[![Português](https://img.shields.io/badge/Portugu%C3%AAs-selecionado-green?style=for-the-badge)](./README.pt-BR.md)

![Curso](https://img.shields.io/badge/curso-An%C3%A1lise%20e%20Desenvolvimento%20de%20Sistemas-blue)
![Instituição](https://img.shields.io/badge/SENAI-2026-red)
![Status](https://img.shields.io/badge/status-ativo-brightgreen)

</div>

---

## 📖 Sobre

Repositório central de tudo o que produzo durante o curso de **Análise e Desenvolvimento de Sistemas (ADS)** no **SENAI**: atividades de aula, diagramas, scripts, modelagem de bancos de dados, páginas web e projetos back-end, organizados por semestre e disciplina.

Alguns projetos maiores ficam em repositórios próprios e estão vinculados aqui como **submódulos Git**.

## 🗂️ Estrutura do repositório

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

## 📚 Conteúdo

### 1° Semestre — 2026

| Disciplina | O que tem aqui | Ferramentas / Tecnologias |
|---|---|---|
| [Sistemas Operacionais (SO)](./1%C2%B0%20Semestre%20-%202026/Sistemas%20Operacionais%20-%20SO%20%28Prof.%20Felipe%20Oliveira%29) | Passo a passo de formatação do Windows, scripts `.bat`, compartilhamento de pastas, casos reais de ataques hackers, missão "O Resgate do Servidor" | Windows, Batch |
| [Levantamento de Requisitos (LR)](./1%C2%B0%20Semestre%20-%202026/Levantamento%20de%20Requisitos%20-%20LR%20%28Prof.%20Felipe%20Oliveira%29) | "O Cliente Confuso", "O Sistema 2.0", brainstorming de telas de aplicativo | Levantamento de requisitos |
| [Arquitetura de Redes e IoT (ARI)](./1%C2%B0%20Semestre%20-%202026/Arquitetura%20de%20Redes%20e%20IoT%20-%20ARI%20%28Prof.%20Andreza%20Quintas%29) | História da internet e backbones, protocolos, portas, IPv4/IPv6, camada de apresentação, Arduino (LEDs em sequência, semáforo) | Redes, Arduino |
| [Lógica de Programação e Algoritmo (LPA)](./1%C2%B0%20Semestre%20-%202026/L%C3%B3gica%20de%20Programa%C3%A7%C3%A3o%20e%20Algoritmo%20-%20LPA%20%28Prof.%20Andreza%20Quintas%29) | Fluxogramas, operadores lógicos, exercícios em Python, atividade de Git e GitHub | LucidChart, Python, VS Code, Git |

### 2° Semestre — 2026

| Disciplina | O que tem aqui | Ferramentas / Tecnologias |
|---|---|---|
| [Banco de Dados (BD)](./2%C2%B0%20Semestre%20-%202026/Banco%20de%20Dados%20-%20BD%20%28Prof.%20Felipe%20Oliveira%29) | Pesquisa de SGBD, Laragon, MER e DER, normalização, DDL, banco *Focinho & Bico Vet* | MySQL, Laragon, SQL |
| [Linguagem de Marcação (LM)](./2%C2%B0%20Semestre%20-%202026/Linguagem%20de%20Marca%C3%A7%C3%A3o%20-%20LM%20%28Prof.%20Felipe%20Oliveira%29) | Wireframes de baixa e média fidelidade, currículo, mídias e site com várias páginas | HTML, wireframe |
| [Projeto Back-End (PBE1)](./2%C2%B0%20Semestre%20-%202026/Projeto%20Back-End%20-%20PBE1%20%28Prof.Andreza%20Quintas%29) | POO, UML, encapsulamento/herança/polimorfismo, treinos de PHP, métodos HTTP GET/POST, pesquisa de Laravel, projetos em equipe | PHP, Laravel, Git |
| [Projetos de Software (PS1)](./2%C2%B0%20Semestre%20-%202026/Projetos%20de%20Software%20-%20PS1%20%28Prof.%20Andreza%20Quintas%29) | SoftVision, CI/CD, metodologias ágeis x clássicas | CI/CD, gestão de projetos |
| [Cursos Transversais](./2%C2%B0%20Semestre%20-%202026/Cursos%20Transversais) | Excel com IA (4 atividades), Marketing com IA (projeto final) | Excel, ferramentas de IA |

### 🔗 Projetos independentes (submódulos)

| Projeto | Descrição | Repositório |
|---|---|---|
| Telefone sem Fio (PBE1 · Atividade 7) | Atividade em PHP / POO | [luiz-souzaa/telefone-sem-fio](https://github.com/luiz-souzaa/telefone-sem-fio) |
| LogisExpress (PBE1 · Atividade 10) | Sistema de logística em Laravel | [luiz-souzaa/LogisExpress](https://github.com/luiz-souzaa/LogisExpress) |
| my.gym (PBE1 · Atividade 11) | Sistema de gestão de academia, projeto em equipe (Laravel, wireframe no Figma, quadro no Trello) | [jadl-studios/my.gym](https://github.com/jadl-studios/my.gym) |

### 🏅 Certificados

Os certificados dos cursos transversais (economia circular, segurança no trabalho, segurança cibernética, ética em IA, Excel, compliance e outros) estão em [Certificados - Cursos Transversais](./Certificados%20-%20Cursos%20Transversais).

## 🚀 Como clonar

Este repositório usa **submódulos**. Para baixar tudo:

```bash
git clone --recurse-submodules https://github.com/luiz-souzaa/senai-ads.git
```

Já clonou sem os submódulos?

```bash
git submodule update --init --recursive
```

## 🛠️ Tecnologias

`Python` · `PHP` · `Laravel` · `HTML` · `SQL / MySQL` · `Arduino` · `Batch` · `Git & GitHub` · `LucidChart` · `Figma` · `Trello` · `Excel`

## 👤 Autor

**Luiz Fernando de Souza**
GitHub: [@luiz-souzaa](https://github.com/luiz-souzaa)

---

<div align="center">Feito com 💙 durante meus estudos no SENAI</div>
