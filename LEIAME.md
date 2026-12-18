# Site do LeafOS

Site estático: um `index.html`, as imagens em `imagens/` e a versão em `versao.js`. Funciona em qualquer hospedagem de arquivos (GitHub Pages, Cloudflare Pages, Netlify ou um servidor próprio). Não precisa de build.

## Publicar uma versão

Depois de gerar a ISO e subir o arquivo para onde ele vai ficar hospedado:

```bash
python3 site/atualizar.py leaf-os-amd64.hybrid.iso --versao 1.0 --url https://ENDERECO/leaf-os-amd64.hybrid.iso
```

Opcional: `--codigo https://github.com/USUARIO/leaf-os` mostra o link do código-fonte no rodapé.

O script calcula o SHA256 e o tamanho, grava tudo em `site/versao.js` e cria o `SHA256SUMS` ao lado da ISO. Enquanto `versao.js` não tiver endereço, o botão aparece como "Download em breve".

## Onde hospedar a ISO

A ISO tem cerca de 2,8 GB, e as releases do GitHub aceitam no máximo 2 GB por arquivo. Opções que aceitam o tamanho:

- **SourceForge**: gratuito, com espelhos pelo mundo, usado por muitas distros
- **Cloudflare R2** ou **Backblaze B2**: armazenamento barato com link direto
- **Torrent** como opção extra, para dividir a banda

## Capturas

As capturas em `imagens/capturas/` são do sistema rodando no VirtualBox (1456 × 819). Para trocar uma, substitua o arquivo mantendo o nome.
