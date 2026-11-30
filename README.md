# RepoLens AI 🔎

A developer-tool dashboard that performs explainable static analysis of a local Python repository: code size, functions, classes, documentation presence and a transparent repository-health score.

## Why it stands out
It treats source code as data and demonstrates AST parsing—the same family of techniques used by linters, IDE tooling and code intelligence systems.

## Stack
Python · Flask · Python AST · recursive filesystem analysis

## Run
```bash
pip install -r requirements.txt
python app.py
```
Then enter the absolute path of any local repository.

## Test
`pytest -q`

## Future work
GitHub API ingestion, dependency graphs, complexity metrics, commit analytics, LLM-generated architecture summaries.
