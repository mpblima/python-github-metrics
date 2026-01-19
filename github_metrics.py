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
    """Busca o MAC ID no README do repositório."""
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/readme"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        content = base64.b64decode(response.json()["content"]).decode()
        for line in content.splitlines():
            if "MAC ID:" in line:
                return line.split("MAC ID:")[1].strip()
    return "Não encontrado"


def process_repository(repo, topic):
    """Processa um repositório e retorna informações se ele possuir o tópico desejado."""
    repo_name = repo["name"]
    owner = repo["owner"]["login"]
    if repository_has_topic(owner, repo_name, topic):
        data_commit, autor_commit = get_last_commit_info(owner, repo_name)
        mac_id = get_mac_id(owner, repo_name)
        print(f"Repositório encontrado: {repo_name}")
        return {
            "nome": repo_name,
            "data_ultimo_commit": data_commit,
            "autor_ultimo_commit": autor_commit,
            "mac_id": mac_id
        }
    return None


def main():
    org = "Maersk-Global"
    topic = "anl-code-metrics"
    print(f"Iniciando processamento dos repositórios com o tópico: {topic}")
    resultado = []
    for repo in fetch_all_repositories(org):
        repo_info = process_repository(repo, topic)
        if repo_info:
            resultado.append(repo_info)
    print(f"\nTotal de repositórios filtrados: {len(resultado)}")


if __name__ == "__main__":
    main()
    main()
