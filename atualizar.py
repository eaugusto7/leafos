import argparse
import hashlib
import json
import time
from pathlib import Path


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        for block in iter(lambda: file.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def human_size(size):
    gigabytes = size / 1024 ** 3
    return f"{gigabytes:.1f} GB".replace(".", ",") if gigabytes >= 1 else f"{size / 1024 ** 2:.0f} MB"


parser = argparse.ArgumentParser(description="Atualiza o site com a versão, o tamanho e o SHA256 da ISO")
parser.add_argument("iso")
parser.add_argument("--versao", required=True)
parser.add_argument("--url", required=True, help="endereço de download da ISO, por exemplo o da release no GitHub")
parser.add_argument("--torrent", default="", help="endereço do arquivo .torrent")
parser.add_argument("--codigo", default="", help="endereço do repositório")
arguments = parser.parse_args()

iso_path = Path(arguments.iso)
checksum = sha256_of(iso_path)
information = {
    "versao": arguments.versao,
    "data": time.strftime("%d/%m/%Y"),
    "tamanho": human_size(iso_path.stat().st_size),
    "sha256": checksum,
    "url": arguments.url,
    "torrent": arguments.torrent,
    "codigo": arguments.codigo,
}
site_directory = Path(__file__).resolve().parent
(site_directory / "versao.js").write_text("window.LEAF_VERSAO = " + json.dumps(information, ensure_ascii=False, indent=2) + ";\n")
(iso_path.parent / "SHA256SUMS").write_text(f"{checksum}  {iso_path.name}\n")
print(f"{iso_path.name}: {checksum}")
