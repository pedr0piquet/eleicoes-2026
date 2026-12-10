# Eleições 2026: análise do resultado presidencial

Análise exploratória dos votos para presidente em 2026, no 1º e no 2º turno, com Python e pandas, usando os dados abertos do TSE.

O notebook principal é o [`perguntas.ipynb`](perguntas.ipynb). Ele está organizado em perguntas:

1. Quais estados e cidades trocaram de vencedor do 1º para o 2º turno?
2. Onde a margem entre os dois candidatos mais mudou?
3. Os votos dos candidatos eliminados parecem ter ido para quem?
4. Os votos brancos e nulos caíram no 2º turno? Onde?
   - 4.1. Os estados que diminuíram brancos e nulos preferiram qual candidato? E os que aumentaram?
5. Quais cidades são as mais polarizadas e quais são as mais divididas?
6. Como votaram os vizinhos? Margem por local de votação dentro de uma zona escolhida pelo usuário.
7. Como o resultado se compara entre as regiões?
8. Alguma seção existe em um turno e não no outro?

Perguntas sobre abstenção e perfil do eleitorado dependem de outras bases do TSE e ficaram para depois.

## Como rodar

### 1. Clonar o repositório

```bash
git clone https://github.com/pedr0piquet/eleicoes-2026.git
cd eleicoes-2026
```

### 2. Criar o ambiente virtual

O projeto usa **Python 3.10** e um ambiente virtual (`.venv`). As versões das bibliotecas estão fixadas em [`requirements.txt`](requirements.txt):

| Biblioteca | Versão | Para quê |
|---|---|---|
| pandas | 2.3.3 | manipulação dos dados |
| matplotlib | 3.10.9 | gráficos |
| ipykernel | 7.3.0 | rodar notebooks no VS Code / Jupyter |

```bash
python -m venv .venv
```

Ativar o ambiente:

| Terminal | Comando |
|---|---|
| PowerShell (Windows) | `.venv\Scripts\Activate.ps1` |
| Git Bash (Windows) | `source .venv/Scripts/activate` |
| Linux / macOS | `source .venv/bin/activate` |

Depois de ativar, instalar as dependências:

```bash
pip install -r requirements.txt
```

### 3. Baixar os dados

Os dados não ficam no repositório, porque o maior arquivo tem 1,6 GB. O script abaixo baixa os arquivos direto do TSE e descompacta cada um na pasta certa:

```bash
python baixar_dados.py
```

| Pasta | Conteúdo | Tamanho do download |
|---|---|---|
| `1t/` | Histórico de totalização, presidente, 1º turno (um CSV por UF) | ~18 MB |
| `2t/` | Histórico de totalização, presidente, 2º turno (um CSV por UF) | ~10 MB |
| `secao/` | Votação por seção eleitoral, presidente, 1º e 2º turno | ~240 MB (1,6 GB descompactado) |

O script pula as pastas que já existem. Para baixar de novo, apague a pasta correspondente.

### 4. Abrir o notebook

Abra o `perguntas.ipynb` no VS Code (com a extensão Jupyter) ou no Jupyter e selecione o kernel `.venv`.

Ler o arquivo por seção usa cerca de 0,6 GB de RAM.

## Notas sobre os dados

- Os CSVs do TSE usam `;` como separador, codificação `latin-1` e vírgula como separador decimal.
- No histórico de totalização, cada linha é uma "foto" da apuração. Para ter o total de votos, some `QT_VOTOS_TOT` (o incremento de cada foto), e não `QT_VOTOS_TOTAL_ACUMULADO`.
- Nos percentuais, os votos válidos excluem brancos, nulos e os votos de candidaturas anuladas na totalização.

## Créditos

Todos os dados vêm do **Tribunal Superior Eleitoral (TSE)**, pelo [Portal de Dados Abertos do TSE](https://dadosabertos.tse.jus.br/dataset/resultados-2026), no conjunto *Resultados – 2026*.

Este projeto não tem vínculo com o TSE. A análise e as interpretações são de responsabilidade do autor.
