# Análise de dados (Python, fora do site)
Fluxo: dados.csv → analisar_dados.py (pandas + matplotlib) → data/graficos.json + assets/charts/*.svg → site.
O navegador só lê os resultados. Nada de Python roda no site.
1. Para cada indicador novo, acrescente linhas em dados.csv (valor, unidade, período, fonte, url) e deixe status=bruta.
2. Confira na fonte original; só então mude para status=verificado (todas as linhas do gráfico, com período preenchido).
3. Instale as dependências fixadas: `python -m pip install -r analysis/requirements.txt`.
4. Rode `python -m unittest discover -s tests -p test_qualidade.py -v` e depois `python analysis/analisar_dados.py`.
Gráficos com qualquer linha não verificada recebem a marca "RASCUNHO" e só aparecem no site com ?dev.
Mapa: python analysis/preparar_mapa.py <ne_50m_admin_0_countries.geojson> (opcional, gera os contornos).

## Integridade e metodologia

- `qualidade.py` verifica as colunas, IDs, combinações de grupos, valores numéricos positivos e finitos, unidades, períodos comparáveis, status e procedência HTTPS dos valores verificados. Para incorporar novos indicadores é preciso definir o esquema e o gráfico explicitamente.
- `data/graficos.json` contém valores tabulares e links das fontes, permitindo consultar as observações sem depender de SVG. O gráfico e a tabela apresentam a mesma base CSV.
- A expectativa de vida ao nascer é uma medida de período, não uma previsão individual. Diferenças nacional–Māori são descritivas e a média nacional inclui a população Māori. Não se pode atribuir causalidade pela comparação.
- A razão entre medianas semanais de rendimentos é 83,2%; não é o indicador oficial de diferença salarial horária, nem demonstra pagamento desigual para o mesmo trabalho. Jornada, composição ocupacional e outras variáveis não são controladas.
- O rótulo `verificado` reflete verificação editorial, não certificação automática: os testes validam estrutura e consistência, não conferem o conteúdo de todas as fontes na internet.
