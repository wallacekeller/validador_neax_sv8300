# PMS Validator – NEAX / SV Series

Validador estrutural de bilhetes PMS baseado no protocolo da central NEC UNIVERGE (SV Series / NEAX).

> ⚠️ **Projeto em fase inicial (versão de testes).**
> Esta é uma versão experimental para estudo, homologação e simulação de integração PMS.

---

## 🎯 Objetivo

Simular e validar mensagens enviadas de um sistema PMS (Property Management System) para a central telefônica, verificando se o bilhete está estruturalmente conforme o manual técnico.

O foco atual é:

- Validação estrutural por posição (offset)
- Identificação automática de Feature
- Validação de campos fixos com padding
- Simulação de resposta ACK / NAK

---

## 🏗️ Arquitetura

O projeto foi organizado utilizando separação por camadas:
