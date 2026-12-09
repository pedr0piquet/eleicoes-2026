"""Baixa os dados da eleição presidencial 2026 do Portal de Dados Abertos do TSE.

Fonte: https://dadosabertos.tse.jus.br/dataset/resultados-2026
Uso:   python baixar_dados.py
"""

import io
import urllib.request
import zipfile
from pathlib import Path

CDN = "https://cdn.tse.jus.br/estatistica/sead"

ARQUIVOS = {
    # pasta de destino: link do .zip
    "1t": f"{CDN}/eleicoes/eleicoes2026/historicototalizacao/Historico_Totalizacao_Presidente_BR_1T_2026.zip",
    "2t": f"{CDN}/eleicoes/eleicoes2026/historicototalizacao/Historico_Totalizacao_Presidente_BR_2T_2026.zip",
    "secao": f"{CDN}/odsele/votacao_secao/votacao_secao_2026_BR.zip",  # ~240 MB
}


def baixar(pasta, url):
    destino = Path(pasta)
    if destino.exists() and any(destino.iterdir()):
        print(f"{pasta}/ já existe, pulando")
        return

    print(f"baixando {url} ...")
    with urllib.request.urlopen(url) as resposta:
        conteudo = resposta.read()

    destino.mkdir(exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(conteudo)) as z:  # descompacta direto da memória
        z.extractall(destino)
    print(f"{pasta}/ ok ({len(list(destino.iterdir()))} arquivos)")


if __name__ == "__main__":
    for pasta, url in ARQUIVOS.items():
        baixar(pasta, url)
