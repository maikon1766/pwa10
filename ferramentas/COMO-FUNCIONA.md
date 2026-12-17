# Como funciona o 🧩 Montar (Mini SK / Caça-Bug)

Cada ferramenta é UM arquivo HTML que funciona sozinho. O Montar NÃO mexe nela: guarda o HTML inteiro dentro de um .js.

- Entrada: os .html na pasta `fontes/` (ou soltos no projeto).
- Saída: `ferramentas/<id>.js` (uma por ferramenta), `ferramentas/ordem.txt` (a ordem) e `ferramentas/hub.html` (página com os cartões; cada ferramenta abre numa caixinha separada, sem misturar código).
- Cada `ferramentas/<id>.js` faz: `(window.CB_FERRAMENTAS = window.CB_FERRAMENTAS || []).push({ id, nome, icone, desc, alimenta, html })`.
- Para pôr num app: no index.html, `<script src="ferramentas/<id>.js"></script>` para cada uma, e o app lê `window.CB_FERRAMENTAS` e abre `ficha.html` num `<iframe srcdoc>`.
- Opcional (receita.json, lista): `[{ "fonte": "fontes/x.html", "id": "x", "nome": "X", "icone": "🧰", "desc": "…", "abrir": "…", "relatorio": "…" }]`. `abrir` = código JS que recebe um arquivo `(f, slot)`; `relatorio` = código JS que devolve o resultado em texto (a "tomada" `window.__hub`).

## O que eu (a IA) devo fazer
- Para criar ou consertar uma ferramenta: mandar o HTML COMPLETO dela, num arquivo só, que funcione sozinho (sem servidor).
- Nunca editar `ferramentas/<id>.js` à mão: muda o HTML original e monta de novo.
- Português do Brasil, simples. Arquivo inteiro, nunca "troque este pedaço".
