# Fontes LaTeX do Caderno Digital

PEREIRA, Ana P. P. *Caderno Digital de Geometria Analítica e Álgebra Linear*: a geometria vetorial da inteligência artificial. 1. ed. Pouso Alegre: UNIFEI, 2026. DOI [10.5281/zenodo.25092556](https://doi.org/10.5281/zenodo.25092556).

Licença CC BY-NC-SA 4.0. É permitido adaptar e redistribuir, sem fins comerciais, com atribuição e sob a mesma licença.

## Estrutura

```
main_caderno_digital.tex        arquivo principal
Capitulos/                      apresentação, licença, 6 capítulos, 6 gabaritos, referências
atividades_computacionais/      Atividade Computacional 01, chamada pelo capítulo 1
figuras/                        logotipo UNIFEI e selo CC BY-NC-SA
figuras_vetores/                12 figuras do capítulo 4
figuras_retas_planos/           8 figuras do capítulo 5
figuras_espacos_rn/             13 figuras do capítulo 6
```

## Como compilar

Compile `main_caderno_digital.tex` com **pdflatex duas vezes** (sumário, número de páginas e referências). No Overleaf, envie a pasta inteira e escolha pdfLaTeX.

Pacotes usados: babel (brazilian), csquotes, amsmath, mathtools, tikz, tcolorbox, titlesec, fancyhdr, lastpage, hyperref, qrcode, enumitem, booktabs, tabularx. Todos fazem parte do TeX Live completo.

## Para adaptar

- **Versão de tela ou de impressão:** no bloco "VERSÃO DO ARQUIVO" do arquivo principal, o arquivo vem com `\versaoimpressafalse` (capa escura, igual ao PDF do DOI). Para imprimir, ative `\versaoimpressatrue` (capa clara e verso em branco).
- **Links dos notebooks:** os endereços ficam em `\linkACum`, `\linkACdois`, `\linkACtres` e `\linkCapSeis`, no arquivo principal. Cada endereço gera o link e o QR code.
- **Dados da disciplina:** semestre, docente e título estão nas macros `\semestre`, `\nomedocente` etc., no arquivo principal.
- **Capítulos:** para gerar um capítulo isolado, comente os outros pares `\input` no corpo do arquivo principal.
