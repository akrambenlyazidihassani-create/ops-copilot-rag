# Ops Copilot RAG — Assistant IA DevOps / Run Support N1-N2 (Python · FastAPI · Docker · Kubernetes)

![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Manifests-326CE5)

Assistant IA d'exploitation **Run / Support N1-N2** en Python (**FastAPI**) capable d'analyser des logs d'incidents Docker / Kubernetes / PostgreSQL, de retrouver le runbook pertinent via un moteur **RAG** léger (TF-IDF / similarité cosinus + support LLM), et de renvoyer un diagnostic structuré + commandes de remédiation.

## Architecture

```mermaid
flowchart LR
    LOG["Incident Log\n(CrashLoopBackOff / OOMKilled / DB Timeout)"] --> API["FastAPI /analyze"]
    API --> RAG["Runbook Retriever\n(Cosine Similarity RAG)"]
    RAG --> KB["Runbooks Base\n(K8s, Docker, PostgreSQL, Nginx)"]
    API --> RES["Diagnostic + Commandes\n+ Niveau de sévérité"]
```

## Démarrage rapide

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8090
```

## Déploiement Kubernetes

```bash
kubectl apply -f k8s/deployment.yaml
```

## Auteur
**Akram Benlyazidi Hassani** — Ingénieur d'État IT (EMSI) · [LinkedIn](https://www.linkedin.com/in/akram-benlyazidihassani-639820455/) · [GitHub](https://github.com/akrambenlyazidihassani-create)
