# Projeto: Eleições 2026 (TSE)

Projeto para reaprender Python, pandas e ciência de dados com os dados da eleição presidencial de 2026.

## Diretrizes
- Objetivo é aprender: entregar **só o que foi pedido** e terminar indicando o **próximo passo**.
- Respostas em português, curtas.
- Ao pedir células: **só gerar as células** no notebook. Não rodar nem mostrar resultados/tabelas no chat (o usuário roda e vê). Resposta = 1-2 linhas + próximo passo.
- Notebooks: comentários curtos inline nos pontos não óbvios (ex.: `encoding="latin-1"  # acentos`). Em `perguntas.ipynb`: markdown com o título de cada pergunta + 1-2 linhas de "como ler" (sinal de margem/variação etc.). Gráficos sempre com título, eixos rotulados e legenda.

## Ambiente
- Python 3.10, ambiente virtual em `.venv/` (pandas, matplotlib, ipykernel; versões em `requirements.txt`).
- Ativar: `.venv\Scripts\Activate.ps1` (PowerShell) ou `source .venv/Scripts/activate` (Git Bash).

## Dados
- `1t/` e `2t/`: `Historico_Totalizacao_Presidente_<UF>_<turno>_2026.csv`, um por UF (`ZZ` = exterior), + `LEIAME.pdf`.
- `secao/votacao_secao_2026_BR.csv`: votos de presidente por seção, 1º e 2º turno (`NR_TURNO`), ~5,7 mi linhas, 1,6 GB. Baixado de `cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip` (arquivos por UF têm todos os cargos). Aqui `CD_MUNICIPIO` vem sem zero à esquerda.
- Fonte: Portal de Dados Abertos do TSE (https://dadosabertos.tse.jus.br/dataset/resultados-2026). Arquivos brutos são somente leitura.
- Dados ficam fora do Git (`.gitignore`); recriar com `python baixar_dados.py` (baixa 1t/, 2t/, secao/).
- Projeto vai para o GitHub: não usar a zona/cidade real do usuário nos notebooks. Exemplo padrão: MG, Uberlândia, zona 278, seção 10.
- Leitura: `sep=";"`, `encoding="latin-1"`, `decimal=","`, `dtype={"CD_MUNICIPIO": str}` (zero à esquerda).
- É um **histórico** da apuração: cada linha = zona × candidato × foto (`ID_TOTALIZACAO`). Brancos e nulos ambos têm `NR_VOTAVEL=-3`; usar `NM_CANDIDATO` como chave.
  - `QT_VOTOS_TOT` = incremento da foto → **somar este** para o total.
  - `QT_VOTOS_TOTAL_ACUMULADO` = acumulado; somar conta em dobro (~10x).
  - `ID_TOTALIZACAO` não é estritamente cronológico.
- 1º turno inteiro: ~1,04 mi linhas × 39 colunas, ~1,2 GB em memória.

## Andamento
- `file-1.ipynb`: junta os CSVs do 1º turno em `t1`, investiga a granularidade e calcula o resultado nacional (Flávio 47,03%, Lula 45,16% dos válidos).
- `file-2.ipynb`: lê a votação por seção (`usecols` + `category` → 0,6 GB), separa `s1`/`s2`, acessa uma seção. Total do 1º turno bate com `t1`, exceto Leonardo Alves de Araujo (5.246 votos aqui, 0 no `t1`: lá foram contados como nulos).
- `file-2.ipynb` (cont.): `por_secao` = pivot largo, 1 linha por turno × seção (~998 mil), 1 coluna por candidato + `TOTAL`. 1T: 499.206 seções; 2T: 499.205.
- `perguntas.ipynb`: notebook principal agora, organizado por pergunta (1, 2, 3, 5, 7, 8, 9, 11). Usa só `secao`; funções `votos_por`, `pct_validos`, `margens`. Margem > 0 = Lula na frente. Cores fixas: `COR_LULA` azul `#257de0`, `COR_FLAVIO` laranja `#f47230`, 1º turno cinza; estilo em `plt.rcParams` na 1ª célula.
- Pendentes por falta de dados: abstenção (4, 6: baixar "detalhe da votação"), perfil do eleitorado (10), situação do Leonardo (12: "candidatos"), renda/custo de vida na pergunta 8.
