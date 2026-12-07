# genai-on-kubernetes

> Running GenAI the production way: LLM-backed agent APIs on Kubernetes across AWS, Azure and GCP.

| Layer | AWS | Azure | GCP |
|-------|-----|-------|-----|
| LLM | Bedrock | Azure OpenAI | Gemini (Vertex AI) |
| Kubernetes | EKS | AKS | GKE Standard |
| Keyless identity | Pod Identity | Workload Identity | Workload Identity |
| Registry | ECR | ACR | Artifact Registry |
| Ingress | ALB Controller | App Gateway for Containers | Gateway API |
| Status | ⏳ | ⏳ | 🚧 |

## Layout
Each cloud folder: `env/` config · `services/` app code · `deploy/` k8s manifests · `infra/` scripts & terraform.

## GCP progress
| # | Stage | Status |
|---|-------|--------|
| 0 | Bootstrap: APIs, budget | ✅ |
| W | Workstation VM + VS Code Remote-SSH | ✅ |
| 1 | FastAPI agent-api → Gemini | ✅ |
| 2 | Container → Artifact Registry | ✅ |
| 3–6 | GKE, Workload Identity, Gateway, Terraform | ⏳ |
