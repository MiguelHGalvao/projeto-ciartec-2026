# CIARTEC 2026 — Oceanic Clarity

## Sobre o projeto
Experiência digital educativa sobre a **Oceania, com foco na Nova Zelândia**, que parte de uma pergunta: *se o clima muda para todos, por que os impactos não são iguais?* O visitante abre o site pelo QR Code do estande e percorre: Oceania → Nova Zelândia → Clima → Desigualdade → Soluções → Quiz → Fontes.

**[Acessar a apresentação do projeto](https://projeto-ciartec-2026.miguelgalvao.com.br)** · [Metodologia e dados](analysis/README.md) · [Revisão técnica para 2027](docs/REVISAO-2027.md)

Esta é uma experiência educacional colaborativa, não um estudo causal nem um modelo científico de previsão. Os gráficos usam seis observações agregadas com períodos identificados; a simulação é qualitativa e ilustrativa. A revisão de 2027 preserva a trilha, os dados originais, a identidade Oceanic Clarity e os créditos da equipe.

## Tecnologias
HTML5, CSS3 e JavaScript puro, com conteúdo em JSON. Sem backend, banco de dados ou framework. O mapa da Oceania é SVG puro, sem biblioteca e **sem chave de API**: os contornos vêm de dados do Natural Earth (domínio público). Depois de gerar e enviar o `assets/geo/oceania.geojson` ao GitHub, o mapa não depende de nenhum serviço externo. Python (Pandas e Matplotlib) é usado **apenas para analisar dados**; nada de Python roda no site.

## Estrutura
```
index.html        css/style.css
js/  app.js (navegação e telas) · quiz.js (quiz) · mapa.js (mapa) · sim.js (simulação da tempestade)
data/  conteudo.json · quiz.json · fontes.json · mapa.json · graficos.json
analysis/  dados.csv · analisar_dados.py · preparar_mapa.py · verificar_projeto.py
assets/  images/ (fotos .webp) · charts/ (SVG gerados) · geo/oceania.geojson (contornos do mapa, gerado)
```

## Fluxo de desenvolvimento
```
Pesquisa → Fontes confiáveis → Dados brutos (analysis/dados.csv)
→ Python + Pandas → Análise → Matplotlib (assets/charts)
→ Dados verificados → JSON (data/) → Frontend
→ Teste local → GitHub → Cloudflare Pages
```
Python analisa. JSON transporta. JavaScript interage. HTML/CSS apresentam.

## Como executar localmente
O site carrega arquivos JSON com `fetch()`, e o navegador **não permite isso abrindo o `index.html` com duplo clique** (`file://`). É preciso um servidor local.
1. **Abrir o terminal na pasta do projeto.** Windows: abra a pasta no Explorador, clique na barra de endereço, digite `cmd` e Enter. Mac/Linux: abra o Terminal e use `cd caminho/da/pasta`.
2. **Verificar o Python:** `python --version` (no Windows também funciona `py --version`). Se não aparecer a versão 3.x, instale em python.org (no Windows, marque "Add Python to PATH").
3. **Iniciar:** `python -m http.server 8000` (Windows: `py -m http.server 8000`). Atalho no Windows: dê duplo clique em `iniciar-servidor.bat`.
4. **Abrir:** http://localhost:8000
5. **Parar:** `Ctrl + C` no terminal.
6. **Pelo celular (mesma rede Wi-Fi):** descubra o IP do computador (`ipconfig` no Windows, `ifconfig` ou `hostname -I` no Mac/Linux) e abra `http://IP:8000` no celular. Se não abrir, libere o Python no firewall; algumas redes de escola bloqueiam a comunicação entre aparelhos.
7. **Modo de revisão:** acrescente `?dev` ao endereço (`http://localhost:8000/?dev`) para ver fotos pendentes, pesquisa bruta e gráficos em rascunho. Ele não faz parte da versão pública.
8. **Teste antes de publicar:** `python analysis/verificar_projeto.py` (JSON, quiz, caminhos, gráficos, marcadores internos e servidor HTTP). Depois, percorra o site todo no computador e no celular e faça o quiz até o fim.

## Como publicar
O projeto é um **site estático**: não há build, backend nem servidor Python em produção. Todos os caminhos são relativos (`css/`, `js/`, `data/`, `assets/`), então funcionam em qualquer hospedagem estática.

**GitHub**
1. Crie um repositório (ex.: `ciartec-oceanic-clarity`) e envie **o conteúdo desta pasta**, de modo que o `index.html` fique na **raiz** do repositório, não dentro de uma subpasta.
2. `git init` · `git add .` · `git commit -m "Versão inicial"` · `git branch -M main` · `git remote add origin URL_DO_REPOSITORIO` · `git push -u origin main`.
3. Use nomes de arquivo em minúsculas e iguais aos do JSON: o servidor distingue maiúsculas de minúsculas, o seu computador pode não distinguir.

**Cloudflare Pages**
1. No painel da Cloudflare: Workers & Pages → Create application → Pages → *Import an existing Git repository* (os nomes dos menus podem mudar) e escolha o repositório.
2. **Framework preset:** None. **Build command:** deixe em branco (a documentação também aceita `exit 0`). **Build output directory:** a pasta onde está o `index.html`; com o `index.html` na raiz, use `/`. Se aparecer "no files uploaded", tente `.`. **Root directory:** vazio. Não é necessária nenhuma variável de ambiente.
3. *Save and Deploy*. O site fica em `nome-do-projeto.pages.dev`. A cada `git push` na branch `main`, ele é publicado de novo.
4. Alternativa sem Git: *Direct Upload*, arrastando a pasta do projeto.

**Testar a versão publicada**
Abra o endereço `.pages.dev` no celular, **com rede móvel (4G)** e não só no Wi-Fi: navegue por todas as abas, abra um endereço direto (`.../#clima`), teste o botão voltar, o mapa, a simulação e o quiz até o resultado, confira as fotos e crie o QR Code a partir do endereço final.

## Mapa
Mapa SVG interativo com 14 países soberanos selecionados nas quatro sub-regiões da Oceania, incluindo Nauru. Contornos locais Natural Earth 1:50m, de domínio público, em `assets/geo/oceania.geojson`. Não há chamadas a CDNs ou APIs geográficas em tempo de execução. Se o recurso falhar, os marcadores permanecem disponíveis. Classificação M49 da ONU, sem representação integral dos territórios nem pretensão de precisão jurídica ou cartográfica.
Reprodução: `python analysis/preparar_mapa.py CAMINHO_DO_GEOJSON_NATURAL_EARTH`. [Origem do GeoJSON](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_50m_admin_0_countries.geojson); blob Git consultado: `9d99f26dc470fcdbd08b062c813005acbdf73ccb`. [Licença Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/).

## Dados e fontes
Cada indicador tem valor, unidade, período, definição e IDs de fontes em `data/fontes.json`. A interface só mostra itens publicados; pesquisa bruta foi retirada do payload e preservada no histórico e no registro editorial. Não existe modo `?dev` como mecanismo de acesso. A data de consulta refere-se à revisão documental via índice web, não à validação de todos os dados brutos. Consulte [o registro editorial](docs/REGISTRO-EDITORIAL.md). A capa editorial gerada por IA é identificada como ilustração, não como fotografia documental. As fotos sem licença comprovada foram retiradas da proposta visual; consulte `FOTOS.md` para os requisitos de futuras imagens documentais.

## Análise de dados
Python é usado para análise, não no site. **Pandas** organiza e trata os dados de `analysis/dados.csv` e calcula diferenças entre grupos; **Matplotlib** gera os gráficos em `assets/charts/` e `analisar_dados.py` escreve `data/graficos.json`. Um gráfico só é publicado quando todas as linhas estão `verificado` e com período preenchido; os resultados verificados são então lidos pelo frontend. Veja `analysis/README.md` e `VALIDACAO.md`.

### Verificações automatizadas

```sh
python -m pip install -r analysis/requirements.txt
python -m unittest discover -s tests -p test_qualidade.py -v
python analysis/analisar_dados.py
python analysis/verificar_projeto.py
```

A CI também verifica a sintaxe JavaScript e testa a navegação, o mapa sem CDN, a simulação, o quiz e os dados tabulares em Chromium a 390 px de largura. O resultado de cada execução fica na aba Actions; alterações não são consideradas homologadas antes de passar pelos testes e pela revisão editorial. Não é necessário adicionar um backend.

## Quiz
Dez perguntas objetivas em `data/quiz.json`, com feedback e explicação a cada resposta. As opções são embaralhadas a cada tentativa (exceto nas perguntas numéricas, marcadas com `"fixo": true`). A pontuação é calculada a partir das respostas e fica só na memória da página (sem `localStorage`, sem coleta de dados). O resultado (X/10, percentual e mensagem conforme o desempenho, com a lista do que revisar) aparece só depois da última resposta, e "Refazer o quiz" zera tudo.

## Estudo de caso profissional

[Oceanic Clarity — estudo de caso](docs/ESTUDO-DE-CASO.md). Domínio planejado (ainda não publicado): `oceanicclarity.miguelgalvao.com.br`.

## Autoria e desenvolvimento
**Desenvolvimento do aplicativo:** Miguel, responsável pela coordenação técnica e pela implementação do aplicativo web.
**Pesquisa e conteúdo:** equipe CIARTEC 2026, conforme as áreas indicadas em Créditos.
**Apoio de IA:** parte do código e da documentação foi produzida com apoio do assistente Claude (Anthropic).
**Projeto:** CIARTEC 2026 — Oceanic Clarity.

## Créditos
Grupo CIARTEC 2026: Isabelly Lavínia (Sociedade), Arthur e Naely (Política), Miguel (Economia), Ana Clara (Gênero), Gabriel (Educação), Gabriel e Naely (Clima). Crédito da ilustração editorial: em `data/conteudo.json`. A pesquisa e os créditos originais permanecem preservados. A revisão técnica e visual de 2027 recebeu apoio do ChatGPT (OpenAI). Contornos do mapa: Natural Earth (domínio público), GeoJSON local selecionado na escala 1:50m.

## Licença e uso
O **código-fonte** está sob a licença MIT (arquivo `LICENSE`). Os **textos e gráficos originais do grupo** podem ser reutilizados com crédito ao projeto (CC BY 4.0). **Fotografias, dados e contornos de terceiros não são cobertos** por essas licenças e mantêm as condições da fonte original, registradas em `data/conteudo.json`, `data/fontes.json` e `FOTOS.md`. Projeto desenvolvido para fins educacionais.
