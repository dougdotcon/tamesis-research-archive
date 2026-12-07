# IEUH — Hipótese da Unidade Experiencial Informacional
**2026-12-07 | v0.1 | proposta filosófica e programa de modelagem; não validado.**
Proveniência: formulação do mantenedor em diálogo de pesquisa, organizada como extensão de [ADCF](README.md), do [atlas Monad](../index.html) e da [síntese Gênesis/Ouroboros](../../90_LEGACY/00_MONADA_THE_BEGENING/docs/09_monada_deus_genesis_ouroboros.md). IEUH e MRRP (modelo recursivo-relacional da psique) são nomes provisórios sugeridos durante a discussão, não reivindicações de prioridade. Esta extensão não modifica os veredictos do Discovery Lab.

## 1. Tese original e distinções
O ciclo de existência de um objeto é postulado como uma única experiência integral (Uno). Fases são recortes do observador, não necessariamente unidades ontológicas independentes. A totalidade pode ter estrutura ramificada e relações internas; o tempo experimentado seria um índice de acesso que delimita a identidade local. O passado e o futuro não são necessariamente compartimentos da organização psíquica; conteúdos distantes podem participar de uma mesma configuração relacional atual. A informação nova participa de uma estrutura preexistente; o significado de uma parte depende do conjunto. A psique é proposta como operação de filtragem, não recipiente; a consciência emerge de operações informacionais, em vez de ser pressuposta como objeto independente. O consciente disponibiliza símbolos, geometria, linguagem, número e ação; o processamento não consciente pode organizar informação afetivamente. A conjectura mais forte de processamento exclusivamente emocional é preservada como proposta original, mas é contrariada por processamento perceptivo, motor e semântico inconsciente. Emoção como ponderação é a variante testável.
A hipótese ontológica acrescenta um Bulk não individualizado, fonte de informação compartilhada entre seres vivos, e uma consciência macro da qual o eu local seria projeção corporificada. O fluxo seria bidirecional, com feedback do mundo material/social. Não há evidência de tal canal, alma compartilhada ou identidade com o bulk físico holográfico. Informação externa a um subsistema não é externa à totalidade. A tese de unidade não implica acesso a informação futura, telepatia ou comunicação com entidades.

## 2. Dois modelos que não devem ser confundidos
- Modelo operacional (MRRP): grafo de representações e memória, recorrência, reativação e atualização. Possui tempo físico, mesmo que a ordem de acesso não seja cronológica.
- Modelo ontológico forte (IEUH): totalidade relacional sem parâmetro temporal fundamental. As relações internas podem definir ordem parcial. A existência de uma estrutura global não significa simultaneidade física de seus eventos. A relatividade não fornece um presente universal nem autoriza violação causal.
- Tensão lógica: se uma totalidade atemporal é fixa, ela não cresce nem recebe novos dados em um metatempo. “Nova informação” deve significar informação nova para um observador local ou nova relação entre recortes. Se a totalidade realmente cresce, é necessário definir uma dinâmica ou ordem de atualização. Ambas são alternativas, não afirmações equivalentes.
- Ramificação pode ser grafo de possibilidades, caminhos condicionais ou histórias alternativas; não implica que todas sejam fisicamente realizadas. Identidade de objeto e critérios de fronteira precisam ser definidos.

```mermaid
flowchart TD
 B["Uno / experiência integral: hipótese ontológica"] -.-> U["Filtro psíquico: seleção / associação"]
 U <-->|"codificação e feedback"| C["Filtro consciente: acesso e auto-modelo"]
 C <-->|"percepção e ação"| R["Corpo, ambiente, sociedade"]
 U --> D["Sonho: amostra parcial e ruidosa"]
 U --> L["Política adaptativa / aprendizagem"]
 L --> C
 R --> U
```

## 3. Formalização mínima
Seja X uma variável aleatória representando histórias completas num espaço de possibilidades Ω; o realizado é x∈Ω. Cada observação Y_i=π_i(X) é uma projeção (eventualmente estocástica). A coleção de projeções não é automaticamente completa. Para projeções determinísticas de X discreto, a perda conjunta é H(X|Y_1,...,Y_k); é zero se a coleção distingue os estados com probabilidade positiva. A desigualdade de processamento de dados vale para uma cadeia de Markov X→U→C: I(X;C)≤I(X;U)≤H(X). Feedback exige modelagem de canais condicionais, não aplicação ingênua dessa desigualdade a todo um ciclo.
Defina G=(V,E,W) como grafo de recortes operacionais. V são representações, E relações, W pesos inferidos. A dinâmica x_(t+1)=F(W_t x_t,u_t) e W_(t+1)=W_t+ΔW_t é temporal; modela reativação sem retrocausalidade. Uma formulação global candidata usa configurações z:V→Z sujeitas a restrições g_e(z_i,z_j)=0 e minimiza J(z)=Σ_i φ_i(z_i)+Σ_e ψ_e(z_i,z_j); a ausência de índice temporal na função objetivo não demonstra atemporalidade física. Ciclos podem ter pontos fixos, oscilações ou divergência. Espectros de Laplaciano não identificam unicamente grafos; testar nulos de mesmo tamanho e grau.
Para eventos discretos A,B: H(A,B)=H(A)+H(B)−I(A;B). A perda de relações não se reduz a I(A;B): dois bits independentes uniformes possuem I(A;B)=0, mas Y=A XOR B é determinado pela dupla, não por cada bit. I(Y;A)=I(Y;B)=0 e I(Y;A,B)=1 bit. Decompor preservando os dados e suas correspondências é reversível; analisar marginais separadamente pode perder dependências ou sinergia. Logo, a impossibilidade absoluta de decomposição não é teorema.
Blockchain é analogia de dependência e proveniência, não modelo de atemporalidade: hashes não reconstituem os dados; o encadeamento tem ordem, proteção contra alteração depende de consenso/âncoras. Um log pode ser imutável sem memória humana ser imutável. Dados podem ser esquecidos, distorcidos ou reconstruídos.

## 4. Ouroboros e fronteiras
```mermaid
flowchart LR
 R[Experiência corporal e social] --> U[Associação não consciente]
 U --> C[Representação consciente]
 C --> A[Ação e interpretação]
 A --> R
 C --> M[Reativação de memória]
 M --> U
```
O Ouroboros descreve realimentação, não prova um loop causal no espaço-tempo. Tempo, espaço, eu/outro, fonte interna/externa, intenção/efeito e representação/objeto constituem possíveis fronteiras operacionais. Alterações de auto-modelo e monitoramento de fonte podem modificar a experiência; transtornos psiquiátricos são multifatoriais. Não são evidência de acesso ao Bulk. Não testar perda de fronteiras por privação de sono, substâncias ou indução de desorientação. Experiências perceptivas no limiar do sono são compatíveis com hipnagogia/hipnopompia, não diagnósticos nem identificação de entidades.

## 5. Projeções descritivas
| Recorte | Interpretação relacional | Alternativa |
|---|---|---|
| Figura incomum | transformação / emergência | imagem de transição sono-vigília |
| Mensagem ética | verdade / orientação | percepção auditiva no limiar do sono |
| Plenitude afetiva | desejo / vínculo | memória emocional, saudade |
| Separação | autonomia / perda | luto, recombinação de memórias |
| Manejo de animais | integração / cautela | simulação narrativa, associação retrospectiva |
As linhas representam classes abstratas, não evidência de que os relatos tenham origem comum. Nenhuma identidade, cronologia íntima, associação mitológica pessoal ou dado de saúde é necessário para o programa público. Jung: função prospectiva, compensação, sombra, individuação e função transcendente são vocabulário interpretativo histórico, não mecanismos comprovados. Khepri e Maat podem ser estudados como símbolos culturais de transformação e verdade, sem atribuir experiências perceptivas a divindades.

## 6. Pergunta científica
Em tarefas com igual orçamento informacional, preservar relações entre recortes melhora previsão prospectiva de comportamento em relação a modelos independentes e sequenciais fortes? A resposta pode ser negativa, e mesmo uma resposta positiva não distingue ontologia Uno de processamento neural ordinário. [Experimentos e critérios](INTEGRAL_TESTS.md), [visualizações](integral.svg), [referências](INTEGRAL_REFERENCES.md).
