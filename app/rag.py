import math
import re
from collections import Counter
from typing import List, Dict

RUNBOOKS: List[Dict] = [
    {
        "id": "RB-K8S-001",
        "title": "Kubernetes CrashLoopBackOff",
        "severity": "HIGH",
        "keywords": "crashloopbackoff pod restart exit code 137 oomkilled container failed kubernetes",
        "diagnosis": "Le conteneur redémarre en boucle (erreur applicative au démarrage ou limite mémoire dépassée OOMKilled).",
        "commands": [
            "kubectl describe pod <pod-name> -n <namespace>",
            "kubectl logs <pod-name> --previous -n <namespace>",
            "kubectl top pod <pod-name> -n <namespace>"
        ],
    },
    {
        "id": "RB-DB-002",
        "title": "PostgreSQL Connection Pool Exhausted / Timeout",
        "severity": "CRITICAL",
        "keywords": "postgresql connection refused timeout pool exhausted too many clients cdbconnection database",
        "diagnosis": "Saturation du pool de connexions PostgreSQL ou indisponibilité réseau du serveur de base de données.",
        "commands": [
            "SELECT count(*), state FROM pg_stat_activity GROUP BY state;",
            "kubectl rollout restart deployment/api-backend",
            "pg_isready -h <db-host> -p 5432"
        ],
    },
    {
        "id": "RB-NGINX-003",
        "title": "502 Bad Gateway / Upstream Timeout",
        "severity": "HIGH",
        "keywords": "502 bad gateway 504 upstream timed out nginx ingress reverse proxy",
        "diagnosis": "Le reverse proxy Nginx/Ingress ne reçoit pas de réponse valide du service upstream.",
        "commands": [
            "kubectl get endpoints <service-name>",
            "nginx -t && systemctl status nginx",
            "curl -I http://<upstream-service>:8080/health"
        ],
    },
]

def _tokenize(text: str) -> Counter:
    return Counter(re.findall(r"[a-z0-9_]+", (text or "").lower()))

def _cosine(a: Counter, b: Counter) -> float:
    common = set(a.keys()) & set(b.keys())
    num = sum(a[k] * b[k] for k in common)
    den = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return num / den if den else 0.0

def retrieve_runbook(log_text: str) -> Dict:
    q = _tokenize(log_text)
    best, best_score = RUNBOOKS[0], -1.0
    for rb in RUNBOOKS:
        score = _cosine(q, _tokenize(rb["title"] + " " + rb["keywords"]))
        if score > best_score:
            best, best_score = rb, score
    return {
        "runbook_id": best["id"],
        "title": best["title"],
        "severity": best["severity"],
        "confidence": round(best_score, 3),
        "diagnosis": best["diagnosis"],
        "recommended_commands": best["commands"],
    }
