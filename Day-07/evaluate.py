import json
from pathlib import Path

import ollama
import numpy as np

EMBED_FILE = Path("embeddings.json")
EMBED_MODEL = "nomic-embed-text"
TOP_K = 5

# Each test: a question and the PDF the answer should come from
TESTS = [
    {"question": "What does a Service do in Kubernetes?", "expected": "03_Kubernetes.pdf"},
    {"question": "What is a ReplicaSet?", "expected": "03_Kubernetes.pdf"},
    {"question": "What is a Docker image?", "expected": "02_Docker_Containers.pdf"},
    {"question": "What is a Terraform state file?", "expected": "05_Terraform_Infrastructure_as_Code.pdf"},
    {"question": "What is an AWS VPC?", "expected": "06_AWS.pdf"},
    {"question": "How does a Jenkins pipeline work?", "expected": "04_CI_CD_Jenkins_GitOps_Ansible.pdf"},
    {"question": "What is a Linux file permission?", "expected": "01_Linux_Shell_Scripting_Networking.pdf"},
    {"question": "What is Prometheus used for?", "expected": "08_Monitoring_Observability_SRE_Scale_Design.pdf"},
]


def load_records():
    return json.loads(EMBED_FILE.read_text(encoding="utf-8"))


def vector_search(question, records, top_k=TOP_K):
    q = np.array(ollama.embed(model=EMBED_MODEL, input=question)["embeddings"][0])
    scored = []
    for r in records:
        v = np.array(r["embedding"])
        score = float(np.dot(q, v) / (np.linalg.norm(q) * np.linalg.norm(v)))
        scored.append((score, r))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [r for _, r in scored[:top_k]]


def main():
    records = load_records()
    hits = 0

    for test in TESTS:
        results = vector_search(test["question"], records)
        found_files = [r["source"] for r in results]
        passed = test["expected"] in found_files
        hits += passed

        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {test['question']}")
        print(f"       expected: {test['expected']}")
        print(f"       got:      {', '.join(sorted(set(found_files)))}\n")

    total = len(TESTS)
    print(f"Score: {hits}/{total} ({hits / total:.0%})")


if __name__ == "__main__":
    main()