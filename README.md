# API de Cadastro — Cenário 2 (Git Flow)

Projeto fictício da disciplina de **Gerência de Configuração de Software (GCS)** usado para
demonstrar o modelo de ramificação **Git Flow**.

## Contexto do cenário

> Projeto maduro, em produção, com ciclos longos. Foco em **estabilidade** e **rastreabilidade**.

## Estrutura de branches (Git Flow)

| Branch          | Papel                                                        |
|-----------------|--------------------------------------------------------------|
| `main`          | Código em produção. Cada merge é uma versão liberada (tag).  |
| `develop`       | Integração contínua do desenvolvimento. Base das features.   |
| `feature/login` | Desenvolvimento da funcionalidade de login.                  |
| `release/v1.0`  | Estabilização da versão 1.0 antes de ir para produção.       |
| `hotfix/v1.0.1` | Correção emergencial de falha em produção.                   |

## Versões

- **v1.0** — primeira versão estável (feature de login).
- **v1.0.1** — hotfix de uma falha crítica encontrada em produção.

## Integrante

- Felipe Antunes Gomes de Sá
