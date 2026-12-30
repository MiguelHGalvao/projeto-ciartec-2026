# Oceanic Clarity — revisão de qualidade para 2027

**Escopo:** manutenção proposta em 30/12/2026, preservando a experiência educacional original e a atribuição do grupo. Sem publicação, merge ou alteração de DNS nesta etapa. O projeto permanece um site estático.

## Evidências e pontos de atenção

| Área | Diagnóstico | Situação nesta revisão |
| --- | --- | --- |
| Dados | CSV com seis observações em dois indicadores. Antes, checagem de publicação aceitava duplicatas, períodos diferentes e metadados incompletos em alguns casos. | Validação estrutural antes de gerar os gráficos; testes de casos inválidos; números preservados. |
| Metodologia | Dois gráficos descritivos, sem controles de causalidade. | Definições, cautelas, dados tabulares e links diretos documentados. |
| Interação | Animação da tempestade podia continuar após navegar para outra seção; observador e fetch do mapa não eram encerrados ao sair. | Cancelamento, tratamento de falhas HTTP e foco no quiz; testes de navegador propostos na CI. |
| Mapa | `assets/geo/oceania.geojson` não existe na árvore original; o CDN é fallback. | Não foi introduzido um novo mapa nem alterada a fronteira; validar procedência/licença e gerar contornos locais em etapa própria. Marcadores funcionam sem geometria externa. |
| Fotografia | Dez imagens existentes usam links do Bing como referência e não têm licença específica registrada; a imagem de Nova Zelândia está ausente. | Não republicar em outros canais. Verificar a origem, a licença e crédito de cada foto; substituir as que não puderem ser licenciadas. Nenhuma fotografia nova ou alteração nos arquivos de imagem nesta etapa. |
| Fontes | Quatro referências sem data de acesso; várias afirmações qualitativas e séries ainda não foram conferidas individualmente. | Auditoria seletiva de dois gráficos; preservar demais dados e registrar o que falta. |
| Pesquisa bruta | `?dev` é apenas configuração de visualização, não controle de acesso. Os JSONs são públicos e não podem conter informações privadas ou documentos sem autorização. | Não acrescentar material confidencial; revisão editorial de conteúdo bruto e atribuições pendente. |

## Conferência seletiva de dados — 30/12/2026

- [Stats NZ, tábuas de vida nacionais e subnacionais 2022–2024](https://www.stats.govt.nz/information-releases/national-and-subnational-period-life-tables-2022-2024/) e [Ministério da Saúde, Health and Independence Report 2025, p. 7](https://www.health.govt.nz/system/files/2026-08/health-and-independence-report-2025.pdf#page=23): 80,1 e 83,5 anos para a população geral (homens e mulheres); 73,7 e 78,0 para Māori. Diferenças de 6,4 e 5,5 anos. Comparação de médias de período, não causalidade.
- [Stats NZ, Labour market statistics (income), trimestre de junho de 2026](https://www.stats.govt.nz/information-releases/labour-market-statistics-income-june-2026-quarter/): medianas semanais de rendimentos de NZ$ 1.538 (homens) e NZ$ 1.280 (mulheres), razão 83,2%. Não equivale à diferença salarial por hora, nem controla ocupação ou jornada.

As seis observações estão consistentes com os resultados recuperados das fontes; a revisão não valida integralmente os outros indicadores, o quiz ou as narrativas. Não atualizar datas de acesso de itens que não foram consultados. Não converter previsões em valores observados.

## Aceite e próximas etapas

1. CI: validação do CSV, geração de metadados, sintaxe JavaScript, checagem existente e quatro testes de navegador. A execução local parcial usou somente os arquivos textuais e os dois gráficos regenerados, sem copiar imagens originais; avisos de fotos nesse ambiente não indicam ausência no repositório remoto. CI em árvore integral e análise visual continuam necessárias.
2. Fotos: conferir a página original, licença específica, autor, legenda, texto alternativo e tamanho; usar material original ou legalmente reutilizável. Não atribuir autoria de terceiros ao projeto. Antes de ampliar o acervo público, verificar também o direito de reutilizar o material colaborativo.
3. Pesquisa: revisar cada indicador e cruzar a definição com a fonte primária; manter período explícito, diferenciar estimativas de dados observados e revisar a contextualização do quiz.
4. Experiência visual: prototipar melhorias de leitura, orientação no mapa, acessibilidade e versão móvel sem descaracterizar a identidade; validar com a equipe quando necessário.
5. Só depois de homologar e aprovar, atualizar o portfólio e preparar um estudo de caso sanitizado para a biblioteca de análises. Não publicar bases sem revisão de licenças e privacidade.

## Revisão visual — 30/12/2026

- Reformulação editorial responsiva: nova capa, navegação em grade no celular, visão geral da trilha, componentes de dados, capítulos, quiz e rodapé. Paleta oceânica e detalhes em âmbar preservados; conteúdo, cifras, narrativa e autoria originais mantidos.
- Capa original gerada com auxílio de IA (OpenAI), ilustrativa e identificada explicitamente como não documental. Não representa um local ou evento real. Arquivo WebP otimizado, 1536 × 1024.
- As dez fotografias de terceiros de licenciamento não comprovado foram retiradas da versão proposta (preservadas na história Git e na versão original). A fotografia ausente não é mais necessária. Não usar imagens antigas nem promover a proposta sem revisão da equipe.
- A tipografia passou a utilizar fontes do sistema, evitando chamadas externas de fontes. Indicador de progresso com semântica acessível, tabelas roláveis com foco, links e alvos táteis, movimento reduzido.
- A geração do contorno local não pôde ser concluída porque o ambiente local não resolveu o DNS do distribuidor. A versão proposta mantém o comportamento anterior de fallback; a pendência de mapa offline e a revisão individual de fontes e perguntas permanecem abertas.
- A revisão não modifica a atribuição da pesquisa original nem os dados dos gráficos. Não substitui revisão editorial ou homologação da equipe.

## Revisão científica e mapa local — 30/12/2026

- 31 cartões de indicadores com referências por ID e unidade/período explícitos; 43 fontes com data de consulta via índice web; 10 perguntas do quiz com fontes e melhor delimitação temporal.
- PIB de junho corrigido conforme revisão de dezembro (1,5% no ano encerrado, 0,0% trimestral); aquecimento histórico e dados até 2025 separados; Gini/pobreza relativa de 2022 rastreados. Limitadas afirmações complementares sem corroborar número ou unidade.
- 14 países soberanos no mapa local (incluindo Nauru). GeoJSON Natural Earth 1:50m, domínio público, origem Git blob `9d99f26dc470fcdbd08b062c813005acbdf73ccb`; não depende de CDN. Contornos generalizados não representam todos os territórios nem limites oficiais.
- Retirada da pesquisa bruta e dos nomes dos pesquisadores do payload público; autoria original preservada no README e histórico. As notas históricas de pesquisa permanecem no registro editorial público e não contêm informação pessoal adicional.
- [Registro editorial](REGISTRO-EDITORIAL.md) e [estudo de caso profissional](ESTUDO-DE-CASO.md) preparados. Domínio proposto aprovado pelo coordenador: oceanicclarity.miguelgalvao.com.br (sem alteração de DNS).
- Validação de integridade, testes editoriais e capturas de navegador; a revisão não equivale à reprodução integral de todas as bases primárias, nem substitui homologação da equipe.
