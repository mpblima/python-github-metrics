# Python GitHub Metrics

Este projeto é uma aplicação em Python que interage com a API do GitHub para buscar repositórios marcados com o tópico "anl-code-metrics". O objetivo é fornecer uma maneira fácil de acessar e listar esses repositórios, seguindo boas práticas de programação, como clean code e desacoplamento.

## Estrutura do Projeto

```
python-github-metrics
├── src
│   ├── __init__.py
│   ├── main.py
│   ├── github_client.py
│   ├── repository_service.py
│   └── config.py
├── tests
│   ├── __init__.py
│   ├── test_github_client.py
│   └── test_repository_service.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalação

Para instalar as dependências do projeto, execute o seguinte comando:

```
pip install -r requirements.txt
```

## Uso

Para executar a aplicação, utilize o seguinte comando:

```
python src/main.py
```

Isso inicializará o cliente do GitHub, buscará repositórios com o tópico "anl-code-metrics" e exibirá a lista no console.

## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests. Para contribuir, siga estas etapas:

1. Fork este repositório.
2. Crie uma nova branch (`git checkout -b feature/nome-da-sua-feature`).
3. Faça suas alterações e commit (`git commit -m 'Adiciona nova feature'`).
4. Envie para o repositório remoto (`git push origin feature/nome-da-sua-feature`).
5. Abra um Pull Request.

## Licença

Este projeto está licenciado sob a MIT License - veja o arquivo [LICENSE](LICENSE) para mais detalhes.