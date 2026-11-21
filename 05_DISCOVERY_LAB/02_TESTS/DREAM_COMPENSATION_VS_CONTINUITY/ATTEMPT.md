# Compensação (Jung) × continuidade nos sonhos — estudo sintético de operacionalização

**Status:** EXPLORATÓRIO, SOMENTE SINTÉTICO (`DISC-DEC-158`, 2026-11-21). Fora do corpo teórico Tamesis.
**Pedido:** instrução humana explícita do autor. **Seeds:** bloco 20260956000-999 (uma seed por célula; verificação analítica usa 20260956990).
**Não é evidência empírica sobre Jung, arquétipos ou sonhos.** Nenhum dado real, nenhum anotador LLM.

## 1. Premissa verificada (e não confirmada)
A busca na web não confirmou dataset aberto pareado (relato de sonho + estado de vigília das mesmas pessoas). Existem desenhos de estudo (Blagrove 2011; Wang et al. 2020; Vallat et al. 2017) e uma tese de teste direto (Hotson 2000); a disponibilidade pública dos dados NÃO foi verificada. Portanto nenhum teste empírico é possível agora.

## 2. O que o estudo sintético mostra (`sim_compensation_vs_continuity.py`, `sim_results.log/.json`)
Modelos geradores: CONT, COMPG (compensação global), COMPT (compensação só na cauda |A|>1, a formulação "unilateralidade" de Jung), NULL, MIX (30% compensam). N∈{100..3000}, confiabilidade da vigília ρ_w∈{1,0,8,0,6}, ruído de anotação ρ_D=0,7, 400 réplicas/célula.

1. **O teste por diferença (D − w) nas caudas é vazio por construção.** `E[s(D−w) | |w|>τ] = (r−1)·E[|w| | |w|>τ]`, negativo para todo r<1 (E|w|=1,525 para τ=1). Verificado analiticamente e por Monte Carlo (concordância em 3-4 casas). Na simulação "detecta compensação" em 100% das réplicas até sob CONT e NULL. Qualquer desenho que olhe "o sonho é menos extremo que a vigília nos extremos" produz falsa compensação por seleção/regressão à média. (Nota: este é o teste ingênuo que EU defini como contraste; não atribuo esse erro a nenhum estudo publicado.)
2. **O teste por sinal da média condicional** (`mean(s·D) < 0` na cauda) controla o falso positivo: 0,000 sob CONT e 0,015-0,033 sob NULL (nominal 0,025; ±0,008 de erro MC). A regra de decisão consegue emitir os três vereditos (COMP em COMPG/COMPT, CONT em CONT, ND em NULL), ao contrário da regra do Estágio 3 de SPARC (lição aplicada).
3. **Poder:** COMPT, N=500: 1,00 (ρ_w=1), 0,82 (0,8), 0,67 (0,6); N=3000: 1,00 em todos. N≈500 pares com vigília de baixa confiabilidade é o mínimo para poder <0,8.
4. **Limite sério (heterogeneidade):** em MIX (30% compensadores), o teste agregado emite CONT em 0,99 das réplicas (N=3000) — **suporte falso à continuidade enquanto 30% dos sujeitos compensam**. O coeficiente agregado é (1−2π)·β; com π<0,5 o sinal agregado é de continuidade. Um desenho transversal de um par por pessoa é cego a compensação em subgrupos; é necessário desenho longitudinal (vários pares por pessoa) com inclinação aleatória por pessoa.

## 3. Rascunho de operacionalização (NÃO pré-registrado, NÃO travado)
- Atitude consciente: medida de vigília independente do relato de sonho, coletada antes do sono, ≥ 2 medições por pessoa (para estimar confiabilidade ρ_w).
- Compensação = sinal oposto da média condicional nas caudas, não "menos extremo".
- Modelo: efeitos mistos, D_ij = β·A_ij + u_i·A_ij + e_ij, com variância da inclinação aleatória reportada; veredito por pessoa/subgrupo, não só agregado.
- Anotador LLM: SOMENTE com protocolo fixo, comparação com codificadores humanos e hipótese falsificável (LLMs foram treinados com o próprio Jung; pedir "ache arquétipos" os encontra).

## 4. O que NÃO foi feito / limites
- Gerador e teste partilham a mesma parametrização (β=0,3, τ=1, ruído gaussiano); o estudo mostra propriedades lógicas/estatísticas dos testes, não plausibilidade empírica dos modelos geradores.
- Sem referee hostil neste ponto do documento (ver adendo, se houver).
- Os buracos 2 (replicação do paradigma de Rosen) e 3 (associação de palavras online) exigem coleta com participantes; não são atacáveis aqui.

---

## 5. Notas e correções datadas do referee hostil (2026-11-21, `DISC-DEC-159`)

Fonte: `referee/REFEREE_REPORT.md`. Reprodução independente (reimplementação do zero, seeds próprias, 1.500-4.000 réplicas) dentro do erro MC; nenhum erro de código. Caem a interpretação e a generalização:

- **Correção (alta):** o teste de sinal só controla falso positivo sob ruído independente, sem viés de anotador e atitude simétrica. Com viés de anotador anti-correlacionado com w (g=−0,15) o NULL dá COMP 0,87; com ruído de w correlacionado com o resíduo do sonho (0,2) dá 0,53; com atitude assimétrica (termo quadrático) dá 0,89. Viés positivo transforma COMPG em CONT (0,81). O critério de refutação de `DISC-DEC-158` só sobrevive na leitura estreita (ruído independente). A afirmação "o teste de sinal controla o falso positivo" vale SÓ sob esses pressupostos.
- **Correção (alta):** o poder de COMPT vem em boa parte da inclinação global negativa do próprio gerador; o teste de sinal tem poder quase igual ao de um slope<0 simples (0,59 vs 0,69, N=500, ρ_w=0,6) e **não distingue COMPT de COMPG**. Um teste específico de cauda calibrado tem tamanho nominal e poder 0,06 (ρ_w=0,6). A Seção 2, item 2, não demonstra identificabilidade de "compensação só na cauda".
- **Correção (média):** "N≈500 é o mínimo para poder <0,8" estava errado/ilegível. Com ρ_w=0,6, poder 0,67 em N=500 e ≈0,88 em N=1000 (conferido no log desta pasta).
- **Nota (média):** a Conclusão 1 é a falácia de Galton conhecida, não um achado. A identidade `(r−1)E|w|` está correta mas supõe E[D|w] linear (sob COMPT não vale: MC −1,97 vs fórmula −1,79); selecionar a cauda numa 2ª medida independente de vigília não muda o resultado. Um teste por diferença bem calibrado não é vazio; o de sinal só ganha em poder. Valor: advertência didática.
- **Nota (média):** a regra emite CONT por não-significância da cauda (ausência de evidência); FP 0,000 sob CONT depende de β=0,3 (β=0 dá ≈0,03); MIX⇒CONT vale para o efeito médio, segue (1−2π)β (π=0,5: ND 0,95; π=0,7: COMP 0,93), e "suporte falso/cego" é exagero: um teste de heterogeneidade de inclinação tem poder 0,71 em N=3000 (1,00 em N=10000). Desenho longitudinal segue necessário para sinal por pessoa.
- **Nota (baixa):** o rótulo "Bonferroni" para α=0,025 está incorreto; o erro de veredito total em NULL ≈5%; tom universal da Seção 2 depende de β=0,3, τ=1, gaussiano e uma seed por célula.

**Saldo honesto:** o estudo sintético NÃO demonstra um teste capaz de distinguir compensação de continuidade; mostra que (i) testes por diferença sem calibração são enganosos (Galton), (ii) o teste por sinal é frágil a viés de anotador e a ruído correlacionado — exatamente o risco de usar LLM como anotador —, e (iii) desenho transversal de um par/pessoa é insuficiente. Nada de novo sobre Jung foi descoberto.
