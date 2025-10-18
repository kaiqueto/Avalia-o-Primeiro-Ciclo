# Avaliação do Primeiro Ciclo

Este projeto é um sistema de gerenciamento desenvolvido em Python. Abaixo estão as informações sobre como instalar, configurar e usar o sistema.

## Estrutura do Projeto

```
Avalia-o-Primeiro-Ciclo
├── src
│   ├── sistemagerenciamento.py  # Lógica principal do sistema
│   ├── __init__.py              # Inicialização do pacote src
│   └── modules
│       └── __init__.py          # Inicialização do pacote modules
├── tests
│   └── test_sistemagerenciamento.py  # Testes automatizados
├── .gitignore                    # Arquivos a serem ignorados pelo Git
├── requirements.txt              # Dependências do projeto
└── README.md                     # Documentação do projeto
```

## Instalação

Para instalar as dependências do projeto, execute o seguinte comando:

```
pip install -r requirements.txt
```

## Uso

Para utilizar o sistema de gerenciamento, execute o arquivo `sistemagerenciamento.py` localizado na pasta `src`. Certifique-se de que todas as dependências estão instaladas corretamente.

## Testes

Os testes automatizados podem ser executados utilizando um framework de testes como o `unittest`. Para rodar os testes, execute o seguinte comando:

```
python -m unittest discover -s tests
```

## Contribuição

Sinta-se à vontade para contribuir com melhorias ou correções. Faça um fork do repositório, faça suas alterações e envie um pull request.

## Licença

Este projeto está licenciado sob a MIT License. Veja o arquivo LICENSE para mais detalhes.