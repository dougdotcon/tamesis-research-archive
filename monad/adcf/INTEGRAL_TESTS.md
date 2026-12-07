# MRRP / IEUH — protocolos e matriz de alegações
**Draft, 2026-12-07. Sem resultados humanos, sem registro central, sem validação ontológica.**
Complementa [ADCF protocols](PROTOCOLS.md) e [claims](CLAIMS.md).

| ID | Estado | Previsão operacional | Nulo / refutação |
|---|---|---|---|
| IEUH-H1 | proposed | relações entre recortes melhoram previsão fora da amostra com orçamento equivalente | modelo independente ou sequencial igual/superior |
| IEUH-H2 | proposed | associação semântica prediz reativação de conteúdo além de distância temporal | tempo/recência e frequência explicam tudo |
| IEUH-H3 | proposed | segmentação que retém fronteiras e vínculos supera segmentação sem vínculos em tarefas relacionais | ausência de ganho ou ganho explicado por capacidade |
| IEUH-H4 | proposed | motivos oníricos codificados cegamente acrescentam previsão prospectiva além de experiência de vigília | baseline de vigília igual/superior |
| IEUH-H5 | exploratory | atualização recorrente melhora transferência com orçamento fixo | replay aleatório, modelo sequencial ou feedforward igual/superior |
| IEUH-O1 | speculative | unidade atemporal e consciência macro | nenhum observável diferencial especificado |
| IEUH-O2 | speculative | psique como canal de Bulk externo ao organismo | sem lei de acoplamento ou experimento discriminante |
| IEUH-O3 | unsupported | transtornos como acesso a consciência macro | explicações clínicas independentes; não usar como hipótese diagnóstica |

## T1 — controle matemático exato
Distribuição de par de bits independentes equiprováveis. Y = XOR. Calcular H(Y|A)=H(Y|B)=1 e H(Y|A,B)=0; acurácia de Bayes 0.5 e 1 respectivamente. Para Y=A, ambos os modelos que conhecem A chegam a 1. Não confundir demonstração de sinergia informacional com evidência de indivisibilidade do universo. O SVG usa estes valores analíticos, não amostras. [Enumeração exata](integral_exact.mjs) (Node >=18; `node integral_exact.mjs`) e [resultado](integral_exact.json). A lógica da enumeração foi executada em JavaScript nesta atualização; o arquivo Node com asserções não foi executado em CI. A tarefa não prova vantagem geral de grafos.

## T2 — comparação computacional proposta
Gerar pares de domínios com motivos relacionais controlados; separar entidades e sementes entre treino e teste; congelar gerador e split. Comparar (a) marginais/bag of events, (b) modelo temporal com posição, (c) grafo com vínculos verdadeiros, (d) grafo permutado preservando graus, (e) baseline sequencial que recebe a mesma informação de vínculos. Equiparar parâmetros, entradas, tempo e orçamento de atualização; não dar ao grafo respostas implícitas. Incluir tarefas sem estrutura relacional, variando tamanho, ruído, recência e distância. Métrica primária log loss fora da amostra; diferença pareada por seed com IC 95%; secundárias acurácia, calibração, custo. Fixar sementes, tamanho e menor efeito relevante antes do teste; exemplo preliminar 30 sementes e redução relativa de 5% de log loss (não justificada ainda, calibrar em piloto separado). Se baseline rico iguala grafo, rejeitar alegação de vantagem estrutural específica. Sem benchmark executado nesta extensão.

## T3 — percepção e memória
Apresentar narrativas neutras equivalentes com segmentação natural, fronteiras arbitrárias ou fronteiras acompanhadas de mapa relacional. Randomizar e contrabalancear; mesmo tempo de exposição, conteúdo e recuperação; medir memória de detalhes e de relações com teste atrasado. Segmentar pode ajudar aprendizagem, como prevê teoria de segmentação de eventos; comparar ambas as hipóteses. Pré-especificar resultado primário, menor efeito relevante, poder, correção de multiplicidade, exclusões e análise cega.

## T4 — diário prospectivo e generalização
Usar protocolo ADCF P0 por 90 dias com codificação cega de motivos e registro de previsões antes de observar resultados. Acrescentar campos: event_id, relation_code, cue_similarity, elapsed_days, prediction_timestamp, alternative_motif, counterexample, coder_confidence. Não inferir datas ou relações ausentes; comparar modelos de recência, saliência, semântica e associação relacional em dias futuros; bloquear divisões por participante e tempo; Brier ou log loss pré-especificado. Avaliar cobertura e dados faltantes. Diário individual não prova mecanismo causal ou generalização; não publicar conteúdo íntimo nem identificadores. Nenhum sonho é obrigação de agir sobre terceiros. Não interpretar sintomas como acesso ontológico.
 
## T5 — fronteira ontológica
Uma teoria atemporal física requer variáveis observáveis, simetrias, lei de acoplamento, condições de consistência, respeito à causalidade relativística e previsões distintas de modelos neurais. Sem isso, não promover O1/O2. Um modelo com restrições globais pode ser resolvido por algoritmos temporais sem demonstrar universo atemporal.

## Roadmap e critérios de parada
1. Definições e revisão bibliográfica; 2. T1 reproduzível; 3. T2 piloto e controles; 4. pré-registro travado por hash e revisão independente; 5. teste confirmatório; 6. relatório negativo/positivo/inconclusivo; 7. aprovação ética antes de qualquer recrutamento. Não alterar o ledger central sem adjudicação formal. Modelos incompatíveis com causalidade, segurança ou dados são revisados ou abandonados.
