# A Geometria Vetorial da Inteligência Artificial

**Geometria Analítica e Álgebra Linear · MATPA2703 · UNIFEI, Campus Pouso Alegre**

Como um vetor ajuda a reconhecer a posição de um sensor? Por que a distância e o ângulo podem apontar para textos diferentes em uma busca? Explore essas perguntas com os projetos e notebooks da disciplina.

[Caderno Digital no Zenodo](https://doi.org/10.5281/zenodo.25092556) · [Site do projeto](https://sites.google.com/unifei.edu.br/geometria-vetorial) · [Baixar todos os materiais](https://github.com/anapereira-bot/geometria-vetorial-ia/archive/refs/heads/main.zip)

## Estudar por capítulo

O Caderno Digital tem seis capítulos. Cada um tem uma página com questões, dicas e resoluções abertas e com a análise de respostas de IA. Tente resolver antes de abrir a dica.

| Capítulo | Teoria | Questões e análise de respostas de IA |
| --- | --- | --- |
| 1. Matrizes e operações matriciais | [PDF](caderno/01-matrizes.pdf) | [Abrir a página](https://anapereira-bot.github.io/geometria-vetorial-ia/estudar/matrizes-e-operacoes.html) |
| 2. Sistemas de equações lineares | [PDF](caderno/02-sistemas-lineares.pdf) | [Abrir a página](https://anapereira-bot.github.io/geometria-vetorial-ia/estudar/sistemas-de-equacoes-lineares.html) |
| 3. Matriz inversa e determinantes | [PDF](caderno/03-matriz-inversa-e-determinantes.pdf) | [Abrir a página](https://anapereira-bot.github.io/geometria-vetorial-ia/estudar/matriz-inversa-e-determinantes.html) |
| 4. Vetores | [PDF](caderno/04-vetores.pdf) | [Abrir a página](https://anapereira-bot.github.io/geometria-vetorial-ia/estudar/vetores.html) |
| 5. Retas e planos | [PDF](caderno/05-retas-e-planos.pdf) | [Abrir a página](https://anapereira-bot.github.io/geometria-vetorial-ia/estudar/retas-e-planos.html) |
| 6. O espaço vetorial ℝⁿ | [PDF](caderno/06-o-espaco-vetorial-rn.pdf) | [Abrir a página](https://anapereira-bot.github.io/geometria-vetorial-ia/estudar/espacos-vetoriais.html) |

[Caderno completo em PDF](caderno/caderno-digital-completo.pdf)

## Projetos integradores

### Terras Raras no Sul de Minas

Que quantidade de cada lote permite atingir as metas de neodímio, praseodímio e disprósio? Use os dados fictícios do roteiro para construir um sistema linear e comparar dois métodos de solução.

[Página do projeto](https://anapereira-bot.github.io/geometria-vetorial-ia/projetos/terras-raras/) · [Ler o problema](projetos/terras-raras/PI_Parte1_Situacao_Problema_Terras_Raras.pdf) · [Abrir no Colab](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/projetos/terras-raras/PI1_Terras_Raras_Aluno.ipynb) · [Consultar a rubrica](projetos/terras-raras/PI1_Rubrica_de_avaliacao.pdf)

Para organizar a entrega, veja o [modelo geral de notebook](projetos/terras-raras/Modelo_GERAL_Notebook_PI_GAAL_2026_2.ipynb) e o [exemplo de relatório sobre pontuação de relevância](projetos/terras-raras/PI_Parte1_Exemplo_Preenchido_GAAL.ipynb).

### Do sensor ao vetor

Use as três componentes da aceleração para identificar a orientação de um micro:bit V2. Compare uma regra geométrica com o método dos vizinhos mais próximos.

[Página do projeto](https://anapereira-bot.github.io/geometria-vetorial-ia/projetos/sensor-ao-vetor/) · [Roteiro e rubricas](projetos/sensor-ao-vetor/PI2_Orientacoes_atividades_entregas_e_rubricas.pdf) · [Abrir no Colab](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/projetos/sensor-ao-vetor/Notebook_Aluno_PI2_Sensor_IA_Microbit.ipynb) · [Instruções do kit](projetos/kit-microbit/LEIA_ME.txt)

- **Com a placa**, use o [firmware guiado](projetos/kit-microbit/microbit_PI_GAAL_IA_FIRMWARE_GUIADO_COMPLETO.hex) e a [ficha de coleta](projetos/kit-microbit/PI2_Ficha_de_coleta_microbit_V2.pdf).
- **Sem a placa**, faça uma demonstração com o [CSV de 840 leituras sintéticas](projetos/kit-microbit/PI2_840_leituras_SINTETICAS.csv). O [gerador em Python](projetos/kit-microbit/gerar_csv_sintetico.py) reproduz a base com a semente 2026. As leituras simuladas servem para testar os cálculos. Para avaliar o sensor, use dados experimentais.

## Notebooks de estudo

Antes de editar, salve uma cópia no Colab. Para usar o Jupyter, baixe o arquivo da coluna à direita.

| Tema | Google Colab | Arquivo |
| --- | --- | --- |
| Matrizes e operações matriciais | [Abrir](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/notebooks/AC01_Matrizes_Aluno.ipynb) | [Notebook](notebooks/AC01_Matrizes_Aluno.ipynb) |
| Sistemas lineares | [Abrir](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/notebooks/AC02_Sistemas_Aluno.ipynb) | [Notebook](notebooks/AC02_Sistemas_Aluno.ipynb) |
| Inversa e determinantes | [Abrir](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/notebooks/AC03_Inversa_Aluno.ipynb) | [Notebook](notebooks/AC03_Inversa_Aluno.ipynb) |
| Embeddings e projeções · investigação | [Abrir](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/notebooks/GAAL_Embeddings_Atividade.ipynb) | [Notebook](notebooks/GAAL_Embeddings_Atividade.ipynb) |
| Embeddings reais · demonstração | [Abrir](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/notebooks/GAAL_Cap06_Embeddings_Projecoes.ipynb) | [Notebook](notebooks/GAAL_Cap06_Embeddings_Projecoes.ipynb) |

## Banco de atividades

Examine seis respostas simuladas de IA. Para cada uma, identifique os passos que exigem verificação e justifique sua conclusão com cálculos ou contraexemplos.

[Atividades em PDF](atividades/GAAL_Analise_Critica_IA_Atividades.pdf) · [Fonte LaTeX](atividades/GAAL_Analise_Critica_IA_Atividades.tex)

## Para docentes

[Guia de aplicação](https://anapereira-bot.github.io/geometria-vetorial-ia/docente/) · [Fontes LaTeX do Caderno](caderno/fontes/) · [Resultados da aplicação 2026.2](https://anapereira-bot.github.io/geometria-vetorial-ia/resultados/)

O guia apresenta a sequência dos seis capítulos, com o que entregar à turma e o que fica com o docente em cada etapa. As fontes LaTeX compilam o Caderno completo com pdfLaTeX; veja o [leia-me das fontes](caderno/fontes/LEIA_ME.md).

| Projeto ou atividade | Executar | Consultar |
| --- | --- | --- |
| Terras Raras | [Abrir no Colab](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/docente/projetos/terras-raras/PI1_Terras_Raras_Resolvido.ipynb) | [Notebook resolvido](docente/projetos/terras-raras/PI1_Terras_Raras_Resolvido.ipynb) |
| Do sensor ao vetor | [Abrir no Colab](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/docente/projetos/sensor-ao-vetor/PI2_Notebook_Resolvido_Professora_Sensor_IA.ipynb) | [Notebook resolvido](docente/projetos/sensor-ao-vetor/PI2_Notebook_Resolvido_Professora_Sensor_IA.ipynb) |
| AC01 · Matrizes | [Abrir no Colab](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/docente/notebooks/AC01_Matrizes_RESOLVIDO_docente.ipynb) | [Notebook resolvido](docente/notebooks/AC01_Matrizes_RESOLVIDO_docente.ipynb) |
| AC02 · Sistemas lineares | [Abrir no Colab](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/docente/notebooks/AC02_Sistemas_RESOLVIDO_docente.ipynb) | [Notebook resolvido](docente/notebooks/AC02_Sistemas_RESOLVIDO_docente.ipynb) |
| AC03 · Inversa e determinantes | [Abrir no Colab](https://colab.research.google.com/github/anapereira-bot/geometria-vetorial-ia/blob/main/docente/notebooks/AC03_Inversa_RESOLVIDO_docente.ipynb) | [Notebook resolvido](docente/notebooks/AC03_Inversa_RESOLVIDO_docente.ipynb) |
| Análise crítica de respostas de IA | [Fonte LaTeX](docente/atividades/GAAL_Analise_Critica_IA_Gabarito.tex) | [Gabarito comentado em PDF](docente/atividades/GAAL_Analise_Critica_IA_Gabarito.pdf) |

Em **Terras Raras**, selecione um dos oito grupos para conferir a solução correspondente. Em **Do sensor ao vetor**, use o [CSV sintético de referência](projetos/kit-microbit/PI2_840_leituras_SINTETICAS.csv) para demonstrar a análise sem a placa.

Os roteiros incluem os critérios da aplicação original de 2026.2. Para discutir similaridade, peça à turma que antecipe o resultado antes de executar a atividade de embeddings.

## Como citar o caderno

PEREIRA, Ana P. P. *Caderno Digital de Geometria Analítica e Álgebra Linear*: a geometria vetorial da inteligência artificial. 1. ed. Pouso Alegre: UNIFEI, 2026. [DOI 10.5281/zenodo.25092556](https://doi.org/10.5281/zenodo.25092556).

**Coordenação e autoria** · [Profa. Ana P. P. Pereira](mailto:anapereira@unifei.edu.br) · [ORCID](https://orcid.org/0000-0001-7433-4319)  
Projeto de Ensino · Edital nº 176/2026/UNIFEI/PRG

A licença [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br) aplica-se ao caderno e aos materiais que a indicam. Marcas institucionais, software e conteúdos de terceiros seguem seus próprios termos.
