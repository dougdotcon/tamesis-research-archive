# REFEREE_REPORT (árbitro hostil independente) — DISC-DEC-158

Reimplementação do zero em `ref_lib.py` (gerador vetorizado; ruído de anotação com variância teórica, não amostral; seeds próprias 777001-777005; 1.500-4.000 réplicas/célula). Logs: `t1.log`, `t2.log`, `t2b.log`, `t3.log`, `t4.log`. Scripts: `t1_repro.py`, `t2_naive.py`, `t2b_proper_diff.py`, `t3_regimes.py`, `t4_mix.py`.

## Veredito geral
Os números do ATTEMPT reproduzem dentro do erro MC. O que cai é a **interpretação**: o teste de sinal NÃO é um teste de compensação em cauda, o "naive" é um espantalho trivial, e a garantia de falso positivo vale só sob premissas de gerador (ruído de w independente de D, sem viés de anotador, linearidade/simetria). Nenhum erro de código encontrado.

## T1 Reprodução (N=500, rho_w=0,6; ATTEMPT -> meu)
- CONT: COMP 0,000 / CONT 0,99 -> 0,000 / 0,991. OK.
- NULL: sign 0,033 -> 0,024 (CONT 0,03 -> 0,021, ND 0,955). OK (nominal 0,025).
- COMPT: COMP 0,67 -> 0,635 (400 reps, EP 0,024: ~1,5 EP, aceitável; meu ruído de D usa var teórica).
- MIX: COMP 0 / CONT 0,39 / ND 0,61 -> 0,001 / 0,376 / 0,624. MIX N=3000: CONT 0,99 -> 0,98. OK.
- Também: COMPG 0,95 (ATTEMPT 0,948), naive=1,000 em todas as células.

## T2 Naive: derivação e espantalho
- Derivação OK: E[s(D-w)|cauda] = (r-1)E|w|, E|w|=1,5251 (analítico), MC 4M amostras concorda em 3-4 casas para r=0..0,99. **Ressalva**: vale só se E[D|w]=r·w (linear) e ambos z-scored; sob COMPT (não linear) não se aplica (MC -1,97 vs fórmula -1,79). O ATTEMPT apresenta a identidade sem essa condição.
- É tautologia (falácia de Galton): sob variáveis z-scored, "sonho menos extremo que vigília na cauda" vale para qualquer r<1, **independe do gerador**. Selecionar a cauda numa 2ª medida independente de vigília (w2) não ajuda: naive continua 1,000. Logo é robusta, mas trivial: "100% sob CONT e NULL" não é achado, é identidade.
- Versão razoável NÃO vazia (nova, `t2b`): regressão D ~ 1 + w + s·1{|w|>tau}, testar g<0 (desvio da cauda em relação à extrapolação linear), SE correto. N=500: tamanho nominal (0,02-0,03) sob CONT/NULL/COMPG/MIX; poder sob COMPT 0,89 (rho_w=1) mas **0,06 (rho_w=0,6) e 0,08 (N=1000)**. Variantes com resíduo in-sample sem corrigir SE são conservadoras (resid_global ≈0) ou anticonservadoras (extrapolação do núcleo, 18% de FP): armadilha de SE, não do conceito.
- Efeito sobre a conclusão 1: o enunciado "teste por diferença é vazio por construção" deve ser restrito ao teste de diferença *não calibrado* (z-score ingênuo). Um teste por diferença calibrado é válido; a vantagem do teste de sinal não é "ele evita a falácia" (qualquer contraste calibrado evita) mas **poder, obtido pela mistura com inclinação global** (ver T3-F). Conclusão 1 enfraquece de "achado" para "advertência didática".

## T3 Teste de sinal: FP e regimes (R=2000, N=500, rho_w=0,6)
- FP≈0 sob CONT **não é estrutural**: depende de β. COMP: β=0 -> 0,032; 0,02 -> 0,013; 0,05 -> 0,007; ≥0,1 -> 0,000. É consequência de β=0,3 grande; o teste é de nível ≤α para a nula composta E[sD|cauda]>=0 (válido), mas "0,000" é artefato do β escolhido. Sob NULL ≈ nominal (0,022-0,032; média 0,026). Correto.
- **Falsa COMP** (verdadeiro modelo NULL ou CONT) nos regimes:
  - viés de anotador anti-correlacionado com w (D_obs += g·w, g=-0,15): NULL -> COMP 0,87; CONT β=0,3, g=-0,3 -> COMP 0,67. (contraste/ancoragem do anotador, ou anotador que vê o contexto de vigília)
  - ruído de w correlacionado com o resíduo do sonho (corr 0,2): NULL -> COMP 0,53; corr 0,5 -> 0,999; CONT β=0,3 corr 0,5 -> COMP 0,26. (mesma fonte/ momento de coleta, estado de humor comum)
  - não linearidade + assimetria: A assimétrica (gamma) e D=-0,3(A²-1): NULL -> COMP 0,89; com A normal, 0,02 (simétrico cancela).
- **Falsa CONT**: viés positivo g=+0,15 sob COMPG -> COMP cai a 0,09; g=+0,3 -> CONT 0,81 (compensação totalmente mascarada). Sob NULL, ruído positivamente correlacionado 0,2 -> CONT 0,65; quad=+0,3 com A assimétrica -> CONT 0,99. COMPT com tau_gen=2 (tese de Jung: só atitude muito unilateral), teste com tau=1: CONT 0,72 (N=500, rho=1), 0,81 (N=1000, rho=0,6); tau_gen=2,5: 0,99. tau_gen=1,5: nada (ND 0,92).
- Dois "vetos" do ATTEMPT dependem do gerador: independência de ruído, ausência de viés de anotador, A simétrica, tau do teste = tau do gerador. O critério de refutação do ledger ("FP COMP>10% sob continuidade com w ruidoso") sobrevive só na leitura estreita (ruído independente); sob viés de anotador/ruído correlacionado o critério é violado.
- CONT por **ausência de evidência**: a regra emite CONT quando a cauda "não é significativamente <0"; tau_gen=2 mostra que subpotência na cauda vira suporte a continuidade.
- Poder atribuído a "COMPT" (T3-F): o teste de sinal tem poder ~igual ao de um simples teste global "slope<0" (N=500, rho 0,6: 0,59 vs 0,69; N=1000: 0,90 vs 0,94). Em COMPT tau=1, β=0,3 a covariância global D~A já é negativa (≈-0,6β). Logo o resultado não demonstra detecção de compensação *só na cauda*; o veredito COMP não separa COMPT de COMPG (o ATTEMPT diz que "emite os três vereditos", mas não distingue as duas formas de compensação). O teste cauda-específico (T2b) tem poder 0,06.

## T4 Heterogeneidade (MIX ⇒ CONT)
- Correto e robusto qualitativamente: o veredito acompanha o coeficiente agregado. N=3000, rho=0,6: π=0,1/0,3 -> CONT 1,00/0,98; π=0,45 -> ND 0,83 (CONT 0,17); π=0,5 -> ND 0,95; π=0,55 -> ND 0,87; π=0,7 -> COMP 0,93.
- Mas "suporte falso à continuidade" é exagero: o veredito sobre o efeito **médio** populacional é correto; falso é só ler como "ninguém compensa". Depende de (1-2π)β com magnitudes iguais: se compensadores têm |β| maior (-0,6 vs +0,3, π=0,3) o agregado ≈0,03 e o veredito é ND 0,83; -0,9 -> COMP 0,33.
- "Cego a compensação em subgrupos" é demasiado forte: com um par/pessoa, heterogeneidade de inclinação aparece como heterocedasticidade Var(D|A) ∝ A². Teste tipo Breusch-Pagan (rho_w=1): poder 0,18 (N=500), 0,71 (N=3000), 1,00 (N=10000), tamanho 0,01-0,04. Detecta a variância das inclinações, não o sinal por pessoa; o longitudinal continua necessário para atribuir sujeito.

## T5 Lista de achados
| # | Achado | Tipo | Sev. |
|---|---|---|---|
| 1 | Teste de sinal é vulnerável a viés de anotador / ruído correlacionado / não linearidade assimétrica: falsa COMP até 0,87-0,999 sob NULL; falsa CONT/mascaramento sob COMPG. "Controla FP" e "veredito alcançável" só valem sob independência de ruído. | ERRO REAL (conclusão 2 sobregeneraliza; qualificar) | ALTA |
| 2 | Poder de "COMPT" é majoritariamente poder do slope global negativo; teste não distingue COMPT de COMPG nem prova compensação "só na cauda". Teste cauda-específico calibrado: poder 0,06 a rho_w=0,6. | ERRO REAL (conclusão 3/2 e descrição de COMPT) | ALTA |
| 3 | Conclusão 1 baseada em teste espantalho (z-score ingênuo); identidade independe do gerador e é falácia de Galton conhecida; teste por diferença calibrado é nominal e não vazio. | ESCLARECIMENTO (reescrever como advertência; não "achado") | MÉDIA |
| 4 | Fórmula (r-1)E\|w\| exige E[D\|w] linear (falha sob COMPT); "100% sob CONT e NULL" é consequência trivial. | ESCLARECIMENTO | BAIXA |
| 5 | "FP 0,000 sob CONT" parece estrutural mas é função de β=0,3 (β=0,02 -> 0,013; β=0 -> ~0,03). | ESCLARECIMENTO | BAIXA-MÉDIA |
| 6 | Regra emite CONT por não-significância da cauda (ausência de evidência); falsa CONT com COMPT de tau_gen>=2 e teste tau=1 (CONT 0,72-0,99). tau do teste ≠ tau do gerador não explorado. | ERRO REAL (regra) / ESCLARECIMENTO | MÉDIA |
| 7 | Item 3 do ATTEMPT: "N≈500 ... é o mínimo para poder <0,8" é ilegível/errado; a 500 e rho_w=0,6 o poder é 0,67 (<0,8), 0,88 só em N=1000 (e 0,82 com rho_w=0,8). | ERRO REAL (texto) | MÉDIA |
| 8 | "MIX ⇒ suporte falso à continuidade" e "cego": veredito sobre média é correto; heterocedasticidade dá poder parcial (0,71 em N=3000); resultado depende de π e de magnitudes iguais (aqui β_c=-β). | ESCLARECIMENTO | MÉDIA |
| 9 | Rótulo "Bonferroni" incorreto: α=0,025 por teste não é correção Bonferroni de 2 testes (ocorre só duas regras de decisão encadeadas); em NULL erro total de veredito ≈5% (COMP 2,5% + CONT 2,5%). | ESCLARECIMENTO | BAIXA |
| 10 | Seção 4 já admite gerador=teste; mas a Seção 2 enuncia em tom universal ("qualquer desenho"; "consegue emitir os três vereditos"). Todos os números dependem de β=0,3, τ=1, gaussiano, 1 seed/célula (EP MC ~0,008 a 0,025). | ESCLARECIMENTO | BAIXA |
| Sem erro de código | Z-score in-sample, tail, t-test unilateral, slope: corretos; seeds por célula independentes. | — | — |
