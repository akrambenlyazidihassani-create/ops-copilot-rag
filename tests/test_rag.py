from app.rag import retrieve_runbook

def test_retrieves_k8s_crashloop_runbook():
    res = retrieve_runbook("Pod api-01 in CrashLoopBackOff with exit code 137 OOMKilled")
    assert res["runbook_id"] == "RB-K8S-001"
    assert res["confidence"] > 0.2

def test_retrieves_postgres_runbook():
    res = retrieve_runbook("CDbConnection failed: too many clients on postgresql pool timeout")
    assert res["runbook_id"] == "RB-DB-002"
