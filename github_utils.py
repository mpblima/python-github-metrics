import base64
import os

import requests

GITHUB_API_URL = "https://api.github.com"
TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.mercy-preview+json"
}


def fetch_all_repositories(org, per_page=100):
    """Gera todos os repositórios de uma organização, paginando os resultados."""
    page = 1
    while True:
        url = f"{GITHUB_API_URL}/orgs/{org}/repos?per_page={per_page}&page={page}"
        response = requests.get(url, headers=HEADERS)
        try:
            repos = response.json()
        except Exception:
            print("Erro ao decodificar resposta da API:", response.text)
            break
        if not isinstance(repos, list) or not repos:
            break
        for repo in repos:
            yield repo
        page += 1


def get_repository_topics(owner, repo_name):
    """Retorna a lista de tópicos de um repositório."""
    repo_url = f"{GITHUB_API_URL}/repos/{owner}/{repo_name}"
    repo_details = requests.get(repo_url, headers=HEADERS).json()
    return repo_details.get("topics", [])


def repository_has_topic(owner, repo_name, topic):
    """Verifica se o repositório possui o tópico desejado."""
    topics = get_repository_topics(owner, repo_name)
    return topic in topics


def get_last_commit_info(owner, repo):
    """Obtém informações do último commit do repositório."""
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/commits"
    commits = requests.get(url, headers=HEADERS).json()
    if commits and isinstance(commits, list):
        last_commit = commits[0]
        date = last_commit["commit"]["committer"]["date"]
        author = last_commit["commit"]["committer"]["name"]
        return date, author
    return None, None


def get_mac_id(owner, repo):
    """Busca o MAC ID na custom property do repositório via GitHub GraphQL API e faz o print da resposta para diagnóstico."""
    import requests

    graphql_url = "https://api.github.com/graphql"
    query = """
    query($owner: String!, $name: String!) {
      repository(owner: $owner, name: $name) {
        customProperties {
          edges {
            node {
              key
              value
            }
          }
        }
      }
    }
    """
    variables = {"owner": owner, "name": repo}
    headers = {
        "Authorization": f"bearer {TOKEN}",
        "Accept": "application/vnd.github+json"
    }
    response = requests.post(
        graphql_url,
        json={"query": query, "variables": variables},
        headers=headers
    )
    print(f"\n[DEBUG] Resposta GraphQL para {owner}/{repo}:")
    print(response.json())
    # Não retorna nada, apenas para diagnóstico
    return "Diagnóstico encerrado"


def process_repository(repo, topic, count):
    """Processa apenas os 2 primeiros repositórios para diagnóstico."""
    if count >= 2:
        print("\nDiagnóstico encerrado após 2 repositórios.")
        exit(0)
    repo_name = repo["name"]
    owner = repo["owner"]["login"]
    if repository_has_topic(owner, repo_name, topic):
        get_mac_id(owner, repo_name)
        print(f"Repositório encontrado: {repo_name}")
        return {
            "nome": repo_name,
            "data_ultimo_commit": None,
            "autor_ultimo_commit": None,
            "mac_id": "Diagnóstico encerrado"
        }
    return None


# No main.py, ajuste o loop:
def main():
    org = "Maersk-Global"
    topic = "anl-code-metrics"
    print(f"Iniciando processamento dos repositórios com o tópico: {topic}")
    resultado = []
    count = 0
    for repo in fetch_all_repositories(org):
        repo_info = process_repository(repo, topic, count)
        count += 1
        if repo_info:
            resultado.append(repo_info)
    print(f"\nTotal de repositórios filtrados: {len(resultado)}")
    save_to_csv(resultado)