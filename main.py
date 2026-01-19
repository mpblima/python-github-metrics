import csv

from github_utils import fetch_all_repositories, process_repository


def save_to_csv(registros, filename="repos.csv"):
    """Salva os registros em um arquivo CSV."""
    with open(filename, mode="w", newline='', encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Nome do repo", "MAC ID", "Data do último commit", "Autor do último commit"])
        for reg in registros:
            writer.writerow([
                reg["nome"],
                reg["mac_id"],
                reg["data_ultimo_commit"],
                reg["autor_ultimo_commit"]
            ])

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
    save_to_csv(resultado)

if __name__ == "__main__":
    main()