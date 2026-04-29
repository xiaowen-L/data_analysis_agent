from core.orchestrator import Orchestrator

def test_pipeline():
    data = [{"a":1,"b":"x"},{"a":2,"b":None}]
    orch = Orchestrator()
    orch.run(iter(data), "test_report.json")
